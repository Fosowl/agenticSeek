
"""
define a generic tool class, any tool can be used by the agent.

A tool can be used by a llm like so:
```<tool name>
<code or query to execute>
```

we call these "blocks".

For example:
```python
print("Hello world")
```
This is then executed by the tool with its own class implementation of execute().
A tool is not just for code tool but also API, internet search, MCP, etc..
"""

import sys
import os
import configparser
from abc import abstractmethod

if __name__ == "__main__": # if running as a script for individual testing
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sources.logger import Logger
from sources.workspace import ensure_work_dir, get_work_dir, resolve_workspace_path
from sources.tools.sandbox import hand_over_path

class Tools():
    """
    Abstract class for all tools.
    """
    def __init__(self):
        self.tag = "undefined"
        self.name = "undefined"
        self.description = "undefined"
        self.client = None
        self.messages = []
        self.logger = Logger("tools.log")
        self.config = configparser.ConfigParser()
        self.work_dir = self.create_work_dir()
        self.executable_blocks_found = False
        self.safe_mode = self.config.getboolean('MAIN', 'safe_mode', fallback=True)
        self.allow_language_exec_bash = False
    
    def get_work_dir(self):
        return self.work_dir
    
    def set_allow_language_exec_bash(self, value: bool) -> None:
        self.allow_language_exec_bash = value 

    def config_exists(self):
        """Check if the config file exists."""
        return os.path.exists('./config.ini')

    def create_work_dir(self):
        """Create and return the isolated agent workspace directory."""
        if self.config_exists():
            self.config.read('./config.ini')
        return ensure_work_dir()

    def resolve_path(self, path: str) -> str:
        """Resolve a path inside the agent workspace, rejecting escapes."""
        return resolve_workspace_path(path, self.work_dir)

    @abstractmethod
    def execute(self, blocks:[str], safety:bool) -> str:
        """
        Abstract method that must be implemented by child classes to execute the tool's functionality.
        Args:
            blocks (List[str]): The codes or queries blocks to execute
            safety (bool): Whenever human intervention is required
        Returns:
            str: The output/result from executing the tool
        """
        pass

    @abstractmethod
    def execution_failure_check(self, output:str) -> bool:
        """
        Abstract method that must be implemented by child classes to check if tool execution failed.
        Args:
            output (str): The output string from the tool execution to analyze
        Returns:
            bool: True if execution failed, False if successful
        """
        pass

    @abstractmethod
    def interpreter_feedback(self, output:str) -> str:
        """
        Abstract method that must be implemented by child classes to provide feedback to the AI from the tool.
        Args:
            output (str): The output string from the tool execution to analyze
        Returns:
            str: The feedback message to the AI
        """
        pass

    def save_block(self, blocks:[str], save_path:str) -> None:
        """
        Save code or query blocks to a file at the specified path.
        Creates the directory path if it doesn't exist.
        Args:
            blocks (List[str]): List of code/query blocks to save
            save_path (str): File path where blocks should be saved
        """
        if save_path is None:
            return
        self.logger.info(f"Saving blocks to {save_path}")
        save_path_dir = os.path.dirname(save_path)
        save_path_file = os.path.basename(save_path)
        if save_path_dir:
            directory = self.resolve_path(save_path_dir)
        else:
            directory = self.work_dir
        file_path = self.resolve_path(os.path.join(directory, save_path_file))
        self._make_agent_dirs(directory)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(blocks))
        hand_over_path(file_path)

    def _make_agent_dirs(self, directory: str) -> None:
        """Create a workspace directory that agent code can write to.

        save_block calls this before it writes a code block into the workspace.
        It creates missing directories and gives only the new ones to the
        unprivileged agent uid (no-op without a privilege drop).

        Args:
            directory (str): Resolved absolute directory inside the workspace.
        """
        missing = []
        path = directory
        while not os.path.exists(path):
            missing.append(path)
            path = os.path.dirname(path)
        if missing:
            self.logger.info(f"Creating directory {directory}")
            os.makedirs(directory)
        for created in missing:
            hand_over_path(created)
    
    def get_parameter_value(self, block: str, parameter_name: str) -> str | None:
        """
        Get a parameter name.
        Args:
            block (str): The block of text to search for the parameter
            parameter_name (str): The name of the parameter to retrieve
        Returns:
            str | None: The value of the parameter, or None when absent
        """
        for param_line in block.split('\n'):
            name, separator, value = param_line.partition('=')
            if separator and name.strip() == parameter_name:
                return value.strip()
        return None
    
    def found_executable_blocks(self):
        """
        Check if executable blocks were found.
        """
        tmp = self.executable_blocks_found
        self.executable_blocks_found = False
        return tmp

    def load_exec_block(self, llm_text: str):
        """
        Extract code/query blocks from LLM-generated text and process them for execution.
        This method parses the text looking for code blocks marked with the tool's tag (e.g. ```python).
        Args:
            llm_text (str): The raw text containing code blocks from the LLM
        Returns:
            tuple[list[str], str | None]: A tuple containing:
                - List of extracted and processed code blocks
                - The path the code blocks was saved to
        """
        code_blocks, save_path, _ = self._parse_exec_blocks(llm_text)
        return code_blocks, save_path

    def load_exec_block_groups(self, llm_text: str):
        """Return executable blocks and the blocks to save at each named path."""
        code_blocks, save_path, save_groups = self._parse_exec_blocks(llm_text)
        if len(save_groups) == 1:
            # One named destination still collects all fragments in the response.
            save_groups[save_path] = code_blocks
        return code_blocks, save_groups

    def load_cut_off_block(self, llm_text: str) -> str | None:
        """
        Find a block that was opened but never closed, e.g. because the reply hit the model's output limit.
        The load_exec_block methods skip such a block, since its content is incomplete.
        Args:
            llm_text (str): The raw text containing code blocks from the LLM
        Returns:
            str | None: The incomplete block, or None when every block is closed
        """
        start_tag = f'```{self.tag}'
        end_tag = '```'
        start_pos = llm_text.find(start_tag)
        while start_pos != -1:
            content_pos = start_pos + len(start_tag)
            end_pos = llm_text.find(end_tag, content_pos)
            if end_pos == -1:
                return llm_text[content_pos:]
            start_pos = llm_text.find(start_tag, end_pos + len(end_tag))
        return None

    def _parse_exec_blocks(self, llm_text: str):
        assert self.tag != "undefined", "Tag not defined"
        start_tag = f'```{self.tag}' 
        end_tag = '```'
        code_blocks = []
        start_index = 0
        save_path = None
        save_groups = {}

        if start_tag not in llm_text:
            return None, None, save_groups

        while True:
            start_pos = llm_text.find(start_tag, start_index)
            if start_pos == -1:
                break

            line_start = llm_text.rfind('\n', 0, start_pos)+1
            leading_whitespace = llm_text[line_start:start_pos]

            end_pos = llm_text.find(end_tag, start_pos + len(start_tag))
            if end_pos == -1:
                break
            content = llm_text[start_pos + len(start_tag):end_pos]
            lines = content.split('\n')
            if leading_whitespace:
                processed_lines = []
                for line in lines:
                    if line.startswith(leading_whitespace):
                        processed_lines.append(line[len(leading_whitespace):])
                    else:
                        processed_lines.append(line)
                content = '\n'.join(processed_lines)

            if ':' in content.split('\n')[0]:
                save_path = content.split('\n')[0].split(':')[1]
                content = content[content.find('\n')+1:]
            self.executable_blocks_found = True
            code_blocks.append(content)
            if save_path is not None:
                save_groups.setdefault(save_path, []).append(content)
            start_index = end_pos + len(end_tag)
        self.logger.info(f"Found {len(code_blocks)} blocks to execute")
        return code_blocks, save_path, save_groups
    
if __name__ == "__main__":
    tool = Tools()
    tool.tag = "python"
    rt = tool.load_exec_block("""```python
import os

for file in os.listdir():
    if file.endswith('.py'):
        print(file)
```
goodbye!
    """)
    print(rt)
