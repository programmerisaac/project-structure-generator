#!/usr/bin/env python3
"""
Directory Structure Builder
Converts text-based directory structures into actual folders and files.

Usage:
    python structure_builder.py
"""

import os
import re
from pathlib import Path
from typing import List, Tuple, Optional


class StructureBuilder:
    """Parses and creates directory structures from text input."""
    
    # Common tree characters used in directory structures
    TREE_CHARS = ['│', '├', '└', '─', '├──', '└──', '|', '+--', '`--', '\\--']
    
    def __init__(self, base_path: str = "."):
        """
        Initialize the structure builder.
        
        Args:
            base_path: Base directory where structure will be created
        """
        self.base_path = Path(base_path).resolve()
        self.created_files = []
        self.created_dirs = []
        
    def clean_line(self, line: str) -> Tuple[str, int]:
        """
        Clean a line and extract indentation level and name.
        
        Args:
            line: Raw line from structure text
            
        Returns:
            Tuple of (cleaned_name, indentation_level)
        """
        # Remove common tree characters
        cleaned = line
        for char in self.TREE_CHARS:
            cleaned = cleaned.replace(char, ' ')
        
        # Calculate indentation (spaces or tabs)
        indent_level = len(line) - len(line.lstrip())
        
        # Extract the actual name (remove extra spaces)
        name = cleaned.strip()
        
        # Remove trailing comments (anything after # that's not part of filename)
        if '#' in name and not name.startswith('#'):
            # Check if # is likely a comment (has space before it)
            parts = name.split('#')
            if len(parts) > 1 and parts[0].strip():
                name = parts[0].strip()
        
        return name, indent_level
    
    def is_file(self, name: str) -> bool:
        """
        Determine if a name represents a file (has extension) or directory.
        
        Args:
            name: Name to check
            
        Returns:
            True if it's a file, False if it's a directory
        """
        # Files typically have extensions
        if '.' in name and not name.startswith('.'):
            return True
        # Special cases: files without extensions but common patterns
        if name in ['README', 'LICENSE', 'Makefile', 'Dockerfile', 'manage.py']:
            return True
        # If ends with /, it's explicitly a directory
        if name.endswith('/'):
            return False
        return False
    
    def parse_structure(self, structure_text: str) -> List[Tuple[str, bool, int]]:
        """
        Parse the structure text into a list of (path, is_file, indent) tuples.
        
        Args:
            structure_text: Multi-line string containing directory structure
            
        Returns:
            List of tuples: (name, is_file, indentation_level)
        """
        lines = structure_text.strip().split('\n')
        parsed = []
        
        for line in lines:
            if not line.strip():
                continue
                
            name, indent = self.clean_line(line)
            
            if not name:
                continue
            
            # Remove trailing / if present
            name = name.rstrip('/')
            
            # Determine if it's a file or directory
            is_file = self.is_file(name)
            
            parsed.append((name, is_file, indent))
        
        return parsed
    
    def build_path_tree(self, parsed_items: List[Tuple[str, bool, int]]) -> List[Tuple[Path, bool]]:
        """
        Build full paths from parsed items considering hierarchy.
        
        Args:
            parsed_items: List of (name, is_file, indent) tuples
            
        Returns:
            List of (full_path, is_file) tuples
        """
        path_tree = []
        dir_stack = []  # Stack to track current directory path
        last_indent = -1
        
        for name, is_file, indent in parsed_items:
            # Adjust directory stack based on indentation
            if indent <= last_indent:
                # Pop directories until we're at the right level
                while dir_stack and len(dir_stack) > (indent // 4):
                    dir_stack.pop()
            
            # Build current path
            if dir_stack:
                current_path = self.base_path / Path(*dir_stack) / name
            else:
                current_path = self.base_path / name
            
            path_tree.append((current_path, is_file))
            
            # If it's a directory, add to stack
            if not is_file:
                dir_stack.append(name)
            
            last_indent = indent
        
        return path_tree
    
    def create_structure(self, structure_text: str, create_init: bool = True, 
                        template_content: Optional[dict] = None) -> dict:
        """
        Create the actual directory structure from text.
        
        Args:
            structure_text: Multi-line string containing directory structure
            create_init: Whether to create __init__.py in Python packages
            template_content: Dict mapping file extensions to template content
            
        Returns:
            Dict with statistics about created files and directories
        """
        self.created_files = []
        self.created_dirs = []
        
        # Default templates
        if template_content is None:
            template_content = {
                '.py': '"""Module docstring."""\n',
                '.md': '# Title\n\nDescription here.\n',
                '.txt': '',
                '.env': '# Environment variables\n',
                '.gitignore': '__pycache__/\n*.pyc\n.env\n',
            }
        
        # Parse the structure
        parsed = self.parse_structure(structure_text)
        path_tree = self.build_path_tree(parsed)
        
        # Create directories and files
        for path, is_file in path_tree:
            try:
                if is_file:
                    # Create parent directory if it doesn't exist
                    path.parent.mkdir(parents=True, exist_ok=True)
                    
                    # Create file with template content if applicable
                    if not path.exists():
                        ext = path.suffix.lower()
                        content = template_content.get(ext, '')
                        path.write_text(content)
                        self.created_files.append(str(path.relative_to(self.base_path)))
                        print(f"  ✓ Created file: {path.relative_to(self.base_path)}")
                else:
                    # Create directory
                    path.mkdir(parents=True, exist_ok=True)
                    self.created_dirs.append(str(path.relative_to(self.base_path)))
                    print(f"  ✓ Created directory: {path.relative_to(self.base_path)}")
                    
                    # Create __init__.py for Python packages
                    if create_init and not any(p.name == '__pycache__' for p in path.parents):
                        init_file = path / '__init__.py'
                        if not init_file.exists():
                            init_file.write_text('"""Package initialization."""\n')
                            self.created_files.append(str(init_file.relative_to(self.base_path)))
                            print(f"  ✓ Created file: {init_file.relative_to(self.base_path)}")
                            
            except Exception as e:
                print(f"  ✗ Error creating {path}: {e}")
        
        return {
            'directories': len(self.created_dirs),
            'files': len(self.created_files),
            'total': len(self.created_dirs) + len(self.created_files)
        }
    
    def preview_structure(self, structure_text: str) -> None:
        """
        Preview what will be created without actually creating anything.
        
        Args:
            structure_text: Multi-line string containing directory structure
        """
        parsed = self.parse_structure(structure_text)
        path_tree = self.build_path_tree(parsed)
        
        print("\n📋 Preview of structure to be created:")
        print("=" * 60)
        
        for path, is_file in path_tree:
            rel_path = path.relative_to(self.base_path)
            icon = "📄" if is_file else "📁"
            print(f"{icon} {rel_path}")
        
        print("=" * 60)
        print(f"Total: {len([p for p, f in path_tree if not f])} directories, "
              f"{len([p for p, f in path_tree if f])} files")


def main():
    """Main function to run the structure builder interactively."""
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 58 + "║")
    print("║" + "  🏗️  Directory Structure Builder".center(58) + "║")
    print("║" + " " * 58 + "║")
    print("╚" + "=" * 58 + "╝")
    print()
    
    # Get base path
    print("📂 Where should the structure be created?")
    base_path = input("   Enter path (press Enter for current directory): ").strip()
    
    if not base_path:
        base_path = "."
    
    # Validate path
    base_path_obj = Path(base_path)
    if not base_path_obj.exists():
        create = input(f"   Directory '{base_path}' doesn't exist. Create it? (y/n): ").lower()
        if create == 'y':
            base_path_obj.mkdir(parents=True, exist_ok=True)
            print(f"   ✓ Created {base_path}")
        else:
            print("   ✗ Aborted")
            return
    
    print("\n📝 Paste your directory structure below.")
    print("   Tips:")
    print("   - Use tree-style format (with ├──, └──, │, etc.) or simple indentation")
    print("   - Files should have extensions (e.g., .py, .js, .txt)")
    print("   - Directories without extensions will be created as folders")
    print("   - Type 'END' on a new line when finished")
    print()
    
    # Collect multi-line input
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except EOFError:
            break
    
    structure_text = '\n'.join(lines)
    
    if not structure_text.strip():
        print("\n✗ No structure provided. Exiting.")
        return
    
    # Initialize builder
    builder = StructureBuilder(base_path)
    
    # Preview
    builder.preview_structure(structure_text)
    
    # Confirm
    print("\n❓ Do you want to create this structure?")
    confirm = input("   (y/n): ").lower()
    
    if confirm != 'y':
        print("\n✗ Cancelled")
        return
    
    # Ask about __init__.py
    print("\n❓ Create __init__.py in Python package directories?")
    create_init = input("   (y/n, default: y): ").lower()
    create_init = create_init != 'n'
    
    # Create structure
    print("\n🔨 Creating structure...")
    print()
    
    stats = builder.create_structure(structure_text, create_init=create_init)
    
    # Summary
    print("\n" + "=" * 60)
    print("✅ Structure created successfully!")
    print("=" * 60)
    print(f"📁 Directories created: {stats['directories']}")
    print(f"📄 Files created: {stats['files']}")
    print(f"📊 Total items: {stats['total']}")
    print(f"📍 Location: {Path(base_path).resolve()}")
    print("=" * 60)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n✗ Interrupted by user")
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()
    

