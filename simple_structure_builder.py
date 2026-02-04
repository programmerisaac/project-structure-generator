#!/usr/bin/env python3
"""
Simple Directory Structure Builder
Quick script to create folders and files from text structure.

Usage:
    python simple_structure_builder.py
    
Or use as a module:
    from simple_structure_builder import create_from_text
    
    structure = '''
    myproject/
        src/
            main.py
            utils.py
        tests/
            test_main.py
        README.md
    '''
    create_from_text(structure)
"""

import os
import sys
from pathlib import Path


def parse_line(line):
    """
    Parse a line to extract filename/dirname and indentation.
    
    Returns: (name, indent_level) or (None, 0) if line is empty
    """
    if not line.strip():
        return None, 0
    
    # Remove common tree drawing characters
    tree_chars = ['│', '├', '└', '─', '|', '+', '`', '\\']
    cleaned = line
    for char in tree_chars:
        cleaned = cleaned.replace(char, ' ')
    
    # Get indentation level (count leading spaces/tabs)
    original_len = len(line)
    stripped = line.lstrip()
    indent = original_len - len(stripped)
    
    # Get the name (remove trailing slashes and comments)
    name = cleaned.strip().rstrip('/')
    
    # Remove comments (text after #)
    if '#' in name:
        parts = name.split('#')
        if parts[0].strip():
            name = parts[0].strip()
    
    if not name:
        return None, 0
        
    return name, indent


def is_file(name):
    """Check if name looks like a file (has extension)."""
    # Common files without extensions
    no_ext_files = {'README', 'LICENSE', 'Makefile', 'Dockerfile', 
                    'Procfile', 'Vagrantfile', 'manage.py'}
    
    if name in no_ext_files:
        return True
    
    # Has extension?
    if '.' in name and not name.startswith('.'):
        return True
    
    return False


def create_from_text(structure_text, base_path='.', verbose=True, create_init_py=True):
    """
    Create directory structure from text.
    
    Args:
        structure_text: Multi-line string with directory structure
        base_path: Where to create the structure
        verbose: Print progress
        create_init_py: Auto-create __init__.py in Python dirs
        
    Returns:
        Dict with created items count
    """
    base = Path(base_path).resolve()
    base.mkdir(parents=True, exist_ok=True)
    
    lines = structure_text.strip().split('\n')
    
    # Track current path at each indentation level
    path_stack = {-1: base}
    
    created = {'dirs': 0, 'files': 0}
    last_indent = -1
    
    for line in lines:
        name, indent = parse_line(line)
        
        if name is None:
            continue
        
        # Determine parent directory based on indentation
        # Find the closest parent indent level
        parent_indent = max([i for i in path_stack.keys() if i < indent], default=-1)
        parent_path = path_stack[parent_indent]
        
        # Create current path
        current_path = parent_path / name
        
        try:
            if is_file(name):
                # Create file
                current_path.parent.mkdir(parents=True, exist_ok=True)
                
                if not current_path.exists():
                    # Add basic content based on file type
                    content = get_template_content(current_path.suffix)
                    current_path.write_text(content)
                    created['files'] += 1
                    
                    if verbose:
                        print(f"  ✓ {current_path.relative_to(base)}")
            else:
                # Create directory
                current_path.mkdir(parents=True, exist_ok=True)
                created['dirs'] += 1
                
                if verbose:
                    print(f"  ✓ {current_path.relative_to(base)}/")
                
                # Create __init__.py for Python packages
                if create_init_py and name not in {'__pycache__', 'migrations', '.git'}:
                    init_file = current_path / '__init__.py'
                    if not init_file.exists() and not (current_path / '*.py').exists():
                        init_file.write_text('')
                        created['files'] += 1
                
                # Update path stack
                path_stack[indent] = current_path
                
        except Exception as e:
            if verbose:
                print(f"  ✗ Error creating {name}: {e}")
    
    return created


def get_template_content(extension):
    """Get basic template content for different file types."""
    templates = {
        '.py': '',
        '.js': '',
        '.ts': '',
        '.jsx': '',
        '.tsx': '',
        '.css': '',
        '.html': '<!DOCTYPE html>\n<html>\n<head>\n    <title>Page</title>\n</head>\n<body>\n    \n</body>\n</html>\n',
        '.md': '# Title\n\n',
        '.txt': '',
        '.json': '{\n    \n}\n',
        '.yml': '',
        '.yaml': '',
        '.env': '',
        '.gitignore': '__pycache__/\n*.pyc\n*.pyo\n*.pyd\n.Python\n.env\n.venv\nvenv/\n',
        '.dockerignore': '__pycache__\n*.pyc\n.git\n.env\n',
    }
    
    return templates.get(extension.lower(), '')


def main():
    """Interactive CLI."""
    print("=" * 60)
    print(" 🏗️  Directory Structure Builder".center(60))
    print("=" * 60)
    print()
    
    # Get target directory
    print("📂 Target directory (press Enter for current):")
    target = input("   > ").strip() or '.'
    
    target_path = Path(target)
    if not target_path.exists():
        create = input(f"   '{target}' doesn't exist. Create? (y/n): ").lower()
        if create == 'y':
            target_path.mkdir(parents=True, exist_ok=True)
        else:
            print("   Cancelled.")
            return
    
    print("\n📝 Paste your structure (type END when done):")
    print()
    
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except (EOFError, KeyboardInterrupt):
            break
    
    structure = '\n'.join(lines)
    
    if not structure.strip():
        print("\n✗ No structure provided.")
        return
    
    # Preview
    print("\n" + "=" * 60)
    print(" 📋 Preview".center(60))
    print("=" * 60)
    
    # Show what will be created
    for line in lines:
        name, indent = parse_line(line)
        if name:
            icon = "📄" if is_file(name) else "📁"
            print(f"{'  ' * (indent // 2)}{icon} {name}")
    
    print("=" * 60)
    
    # Confirm
    confirm = input("\n❓ Create this structure? (y/n): ").lower()
    if confirm != 'y':
        print("✗ Cancelled.")
        return
    
    # Create __init__.py option
    init_py = input("❓ Auto-create __init__.py? (y/n): ").lower() != 'n'
    
    # Create
    print("\n🔨 Creating structure...\n")
    
    stats = create_from_text(structure, target, verbose=True, create_init_py=init_py)
    
    # Summary
    print("\n" + "=" * 60)
    print(" ✅ Done!".center(60))
    print("=" * 60)
    print(f"  📁 Directories: {stats['dirs']}")
    print(f"  📄 Files: {stats['files']}")
    print(f"  📍 Location: {target_path.resolve()}")
    print("=" * 60)


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n✗ Interrupted")
        sys.exit(1)




