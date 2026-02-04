#!/usr/bin/env python3
"""
Batch Structure Builder
Create multiple project structures from files or templates.

Usage:
    # From file
    python batch_structure_builder.py structure.txt
    
    # From template
    python batch_structure_builder.py --template django
    
    # Interactive mode
    python batch_structure_builder.py
"""

import sys
import argparse
from pathlib import Path
from simple_structure_builder import create_from_text, parse_line, is_file


# Predefined templates
TEMPLATES = {
    'django-basic': '''
myproject/
    manage.py
    requirements.txt
    README.md
    .env.example
    .gitignore
    myproject/
        __init__.py
        settings.py
        urls.py
        wsgi.py
        asgi.py
    apps/
        core/
            __init__.py
            models.py
            views.py
            urls.py
            admin.py
            apps.py
            templates/
                core/
                    base.html
    static/
        css/
            style.css
        js/
            app.js
    templates/
        base.html
    ''',
    
    'django-saas': '''
myproject/
    manage.py
    requirements.txt
    README.md
    .env.example
    .gitignore
    docker-compose.yml
    Dockerfile
    core/
        __init__.py
        models.py
        views.py
        urls.py
        middleware.py
        context_processors.py
        templates/
            core/
                base.html
                landing.html
    accounts/
        __init__.py
        models.py
        views.py
        urls.py
        forms.py
        services.py
        templates/
            accounts/
                login.html
                register.html
                dashboard.html
    api/
        __init__.py
        serializers.py
        views.py
        urls.py
    billing/
        __init__.py
        models.py
        services.py
        webhooks.py
    static/
        css/
        js/
        images/
    templates/
    ''',
    
    'fastapi': '''
myproject/
    main.py
    requirements.txt
    README.md
    .env.example
    .gitignore
    app/
        __init__.py
        api/
            __init__.py
            routes/
                __init__.py
                users.py
                items.py
            dependencies.py
        core/
            __init__.py
            config.py
            security.py
        models/
            __init__.py
            user.py
        schemas/
            __init__.py
            user.py
        services/
            __init__.py
            user_service.py
        db/
            __init__.py
            database.py
    tests/
        __init__.py
        test_api.py
    ''',
    
    'flask': '''
myproject/
    app.py
    requirements.txt
    README.md
    .env.example
    .gitignore
    app/
        __init__.py
        models.py
        routes.py
        forms.py
        templates/
            base.html
            index.html
        static/
            css/
                style.css
            js/
                app.js
    tests/
        test_app.py
    ''',
    
    'react': '''
myproject/
    package.json
    README.md
    .gitignore
    public/
        index.html
        favicon.ico
    src/
        App.js
        App.css
        index.js
        index.css
        components/
            Header.js
            Footer.js
        pages/
            Home.js
            About.js
        utils/
            api.js
            helpers.js
        hooks/
            useAuth.js
    ''',
    
    'python-package': '''
mypackage/
    README.md
    setup.py
    requirements.txt
    .gitignore
    LICENSE
    mypackage/
        __init__.py
        core.py
        utils.py
    tests/
        __init__.py
        test_core.py
    docs/
        index.md
    examples/
        example.py
    ''',
}


def read_structure_from_file(filepath):
    """Read structure from a text file."""
    path = Path(filepath)
    if not path.exists():
        print(f"✗ File not found: {filepath}")
        return None
    
    return path.read_text()


def list_templates():
    """Display available templates."""
    print("\n📚 Available Templates:")
    print("=" * 60)
    for name in TEMPLATES.keys():
        print(f"  • {name}")
    print("=" * 60)


def create_from_template(template_name, target_dir='.'):
    """Create structure from a predefined template."""
    if template_name not in TEMPLATES:
        print(f"✗ Template '{template_name}' not found.")
        print("\nAvailable templates:")
        for name in TEMPLATES.keys():
            print(f"  • {name}")
        return False
    
    structure = TEMPLATES[template_name]
    
    print(f"\n🏗️  Creating from template: {template_name}")
    print(f"📍 Target: {Path(target_dir).resolve()}")
    print()
    
    stats = create_from_text(structure, target_dir, verbose=True)
    
    print("\n" + "=" * 60)
    print(" ✅ Template created successfully!".center(60))
    print("=" * 60)
    print(f"  📁 Directories: {stats['dirs']}")
    print(f"  📄 Files: {stats['files']}")
    print("=" * 60)
    
    return True


def batch_create(structure_file, output_base='.'):
    """
    Create multiple structures from a batch file.
    
    Batch file format:
        PROJECT_NAME_1:
        structure...
        
        PROJECT_NAME_2:
        structure...
    """
    content = read_structure_from_file(structure_file)
    if not content:
        return
    
    projects = {}
    current_project = None
    current_structure = []
    
    for line in content.split('\n'):
        # Check if line is a project header (ends with :)
        if line.strip().endswith(':') and not line.strip().startswith(' '):
            if current_project and current_structure:
                projects[current_project] = '\n'.join(current_structure)
            
            current_project = line.strip().rstrip(':')
            current_structure = []
        else:
            if current_project:
                current_structure.append(line)
    
    # Add last project
    if current_project and current_structure:
        projects[current_project] = '\n'.join(current_structure)
    
    # Create all projects
    print(f"\n🔨 Creating {len(projects)} project(s)...\n")
    
    for project_name, structure in projects.items():
        print(f"\n📦 Creating project: {project_name}")
        print("-" * 60)
        
        project_path = Path(output_base) / project_name
        stats = create_from_text(structure, project_path, verbose=True)
        
        print(f"  ✓ {project_name}: {stats['dirs']} dirs, {stats['files']} files")


def main():
    parser = argparse.ArgumentParser(
        description='Create directory structures from text or templates'
    )
    
    parser.add_argument(
        'input',
        nargs='?',
        help='Structure file or template name'
    )
    
    parser.add_argument(
        '-t', '--template',
        help='Use a predefined template'
    )
    
    parser.add_argument(
        '-o', '--output',
        default='.',
        help='Output directory (default: current directory)'
    )
    
    parser.add_argument(
        '-l', '--list-templates',
        action='store_true',
        help='List available templates'
    )
    
    parser.add_argument(
        '-b', '--batch',
        action='store_true',
        help='Process as batch file (multiple projects)'
    )
    
    args = parser.parse_args()
    
    # List templates
    if args.list_templates:
        list_templates()
        return
    
    # Use template
    if args.template:
        create_from_template(args.template, args.output)
        return
    
    # Batch mode
    if args.batch and args.input:
        batch_create(args.input, args.output)
        return
    
    # From file
    if args.input:
        structure = read_structure_from_file(args.input)
        if structure:
            print(f"\n🏗️  Creating structure from: {args.input}")
            print(f"📍 Target: {Path(args.output).resolve()}\n")
            
            stats = create_from_text(structure, args.output, verbose=True)
            
            print("\n" + "=" * 60)
            print(" ✅ Structure created!".center(60))
            print("=" * 60)
            print(f"  📁 Directories: {stats['dirs']}")
            print(f"  📄 Files: {stats['files']}")
            print("=" * 60)
        return
    
    # Interactive mode
    print("=" * 60)
    print(" 🏗️  Batch Structure Builder".center(60))
    print("=" * 60)
    print("\nOptions:")
    print("  1. Create from file")
    print("  2. Use template")
    print("  3. Interactive (paste structure)")
    print("  4. List templates")
    
    choice = input("\nSelect option (1-4): ").strip()
    
    if choice == '1':
        filepath = input("Enter structure file path: ").strip()
        structure = read_structure_from_file(filepath)
        if structure:
            target = input("Target directory (press Enter for current): ").strip() or '.'
            stats = create_from_text(structure, target, verbose=True)
            print(f"\n✅ Created {stats['dirs']} dirs, {stats['files']} files")
    
    elif choice == '2':
        list_templates()
        template = input("\nEnter template name: ").strip()
        target = input("Target directory (press Enter for current): ").strip() or '.'
        create_from_template(template, target)
    
    elif choice == '3':
        print("\n📝 Paste structure (type END when done):\n")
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
        if structure.strip():
            target = input("\nTarget directory (press Enter for current): ").strip() or '.'
            stats = create_from_text(structure, target, verbose=True)
            print(f"\n✅ Created {stats['dirs']} dirs, {stats['files']} files")
    
    elif choice == '4':
        list_templates()
    
    else:
        print("✗ Invalid option")


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n✗ Interrupted")
        sys.exit(1)


