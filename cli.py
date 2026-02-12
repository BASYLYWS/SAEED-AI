#!/usr/bin/env python3
"""
SAEED AI System - CLI Interface
Advanced Command Line Interface with Modern Features
"""

import argparse
import json
import sys
import os
from pathlib import Path
from typing import Optional
import subprocess

# Fix paths for local development
current_dir = Path(__file__).parent.absolute()
sys.path.insert(0, str(current_dir))
sys.path.insert(0, str(current_dir / "src"))

# Import modules
try:
    from code_generator import CodeGenEngine, CodeGenerationRequest
    from code_analyzer import SmartCodeAnalyzer, CodeQualityAnalyzer
    from ml_engine import CodeMLEngine
    from database import LearningDatabase
    MODULES_AVAILABLE = True
except ImportError as e:
    print(f"⚠️  Warning: Some modules not available: {e}")
    MODULES_AVAILABLE = False

# ============================================
# CLI Art & Styling
# ============================================

BANNER = """
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║   ███████╗ █████╗ ███████╗███████╗██████╗     █████╗ ██╗     ║
║   ██╔════╝██╔══██╗██╔════╝██╔════╝██╔══██╗   ██╔══██╗██║     ║
║   ███████╗███████║█████╗  █████╗  ██║  ██║   ███████║██║     ║
║   ╚════██║██╔══██║██╔══╝  ██╔══╝  ██║  ██║   ██╔══██║██║     ║
║   ███████║██║  ██║███████╗███████╗██████╔╝██╗██║  ██║███████╗║
║   ╚══════╝╚═╝  ╚═╝╚══════╝╚══════╝╚═════╝ ╚═╝╚═╝  ╚═╝╚══════╝║
║                                                              ║
║              AI-Powered Code Generation System               ║
║                     Version 2.0.0                            ║
╚══════════════════════════════════════════════════════════════╝
"""

COLORS = {
    'header': '\033[95m',
    'blue': '\033[94m',
    'cyan': '\033[96m',
    'green': '\033[92m',
    'warning': '\033[93m',
    'fail': '\033[91m',
    'end': '\033[0m',
    'bold': '\033[1m'
}

def print_color(text: str, color: str = 'blue'):
    """Print colored text"""
    print(f"{COLORS.get(color, '')}{text}{COLORS['end']}")

def print_success(text: str):
    print_color(f"✅ {text}", 'green')

def print_error(text: str):
    print_color(f"❌ {text}", 'fail')

def print_warning(text: str):
    print_color(f"⚠️  {text}", 'warning')

def print_info(text: str):
    print_color(f"ℹ️  {text}", 'cyan')

# ============================================
# Argument Parser
# ============================================

def create_parser() -> argparse.ArgumentParser:
    """Create CLI argument parser"""
    parser = argparse.ArgumentParser(
        prog='saeed-ai',
        description='SAEED AI System - منظومة ذكاء اصطناعي متكاملة',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  saeed-ai server --port 5000 --debug
  saeed-ai generate "Calculate factorial" --language python
  saeed-ai analyze myfile.py --format json
  saeed-ai fix myfile.py --error "SyntaxError"
  saeed-ai optimize myfile.py --target performance
  saeed-ai scan myfile.py
  saeed-ai stats --days 7
        """
    )

    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Server command
    server_parser = subparsers.add_parser('server', help='Run web server')
    server_parser.add_argument('--host', default='0.0.0.0', help='Host address')
    server_parser.add_argument('-p', '--port', type=int, default=5000, help='Port number')
    server_parser.add_argument('--debug', action='store_true', help='Enable debug mode')

    # Generate command
    gen_parser = subparsers.add_parser('generate', help='Generate code from description')
    gen_parser.add_argument('description', help='Code description')
    gen_parser.add_argument('-l', '--language', default='python', 
                           choices=['python', 'javascript', 'java', 'cpp', 'go', 'rust'],
                           help='Programming language')
    gen_parser.add_argument('-t', '--type', default='function',
                           choices=['function', 'class', 'script', 'module'],
                           help='Code type')
    gen_parser.add_argument('--input', help='Input signature (e.g., "n: int")')
    gen_parser.add_argument('--output', help='Output signature (e.g., "int")')
    gen_parser.add_argument('-o', '--output-file', help='Save to file')
    gen_parser.add_argument('--temperature', type=float, default=0.7, help='Generation temperature')

    # Analyze command
    analyze_parser = subparsers.add_parser('analyze', help='Analyze code quality')
    analyze_parser.add_argument('file', help='Code file to analyze')
    analyze_parser.add_argument('--format', choices=['text', 'json'], default='text',
                               help='Output format')
    analyze_parser.add_argument('-o', '--output', help='Save report to file')

    # Fix command
    fix_parser = subparsers.add_parser('fix', help='Fix code errors')
    fix_parser.add_argument('file', help='Code file to fix')
    fix_parser.add_argument('--error', help='Error message or type')
    fix_parser.add_argument('-o', '--output', help='Save fixed code to file')

    # Optimize command
    optimize_parser = subparsers.add_parser('optimize', help='Optimize code')
    optimize_parser.add_argument('file', help='Code file to optimize')
    optimize_parser.add_argument('--target', default='performance',
                                choices=['performance', 'readability', 'memory'],
                                help='Optimization target')
    optimize_parser.add_argument('-o', '--output', help='Save optimized code to file')

    # Scan command
    scan_parser = subparsers.add_parser('scan', help='Scan for vulnerabilities')
    scan_parser.add_argument('file', help='Code file to scan')
    scan_parser.add_argument('--format', choices=['text', 'json'], default='text',
                            help='Output format')

    # Stats command
    stats_parser = subparsers.add_parser('stats', help='Show system statistics')
    stats_parser.add_argument('--days', type=int, default=30, help='Number of days')

    # Init command
    init_parser = subparsers.add_parser('init', help='Initialize system')
    init_parser.add_argument('--force', action='store_true', help='Force reinitialization')

    return parser

# ============================================
# Command Handlers
# ============================================

def cmd_server(args):
    """Run web server"""
    print_info("Starting web server...")

    try:
        # Set environment variables
        os.environ['FLASK_PORT'] = str(args.port)
        os.environ['FLASK_HOST'] = args.host
        if args.debug:
            os.environ['FLASK_DEBUG'] = '1'

        # Import and run
        from web.app import app

        print_success(f"Server running at http://{args.host}:{args.port}")
        print_info("Press Ctrl+C to stop")

        app.run(
            host=args.host,
            port=args.port,
            debug=args.debug,
            threaded=True
        )
        return 0

    except ImportError as e:
        print_error(f"Cannot import web app: {e}")
        print_info("Make sure Flask is installed: pip install flask")
        return 1
    except Exception as e:
        print_error(f"Server error: {e}")
        return 1

def cmd_generate(args):
    """Generate code"""
    if not MODULES_AVAILABLE:
        print_error("AI modules not available")
        return 1

    print_info(f"Generating {args.language} code...")

    try:
        engine = CodeGenEngine(use_cache=True)

        request = CodeGenerationRequest(
            description=args.description,
            language=args.language,
            code_type=args.type,
            input_signature=args.input,
            output_signature=args.output,
            temperature=args.temperature
        )

        result = engine.generate_code(request)

        if result.get('status') == 'success':
            print_success("Code generated successfully!")
            print()
            print_color("=" * 60, 'header')
            print_color("Generated Code:", 'cyan')
            print_color("=" * 60, 'header')
            print(result['generated_code'])
            print_color("=" * 60, 'header')
            print()
            print_info(f"Quality Score: {result.get('quality_score', 0):.1f}/100")
            print_info(f"Execution Time: {result.get('execution_time_ms', 0):.1f}ms")

            if args.output_file:
                with open(args.output_file, 'w', encoding='utf-8') as f:
                    f.write(result['generated_code'])
                print_success(f"Saved to: {args.output_file}")
        else:
            print_error("Generation failed")
            return 1

    except Exception as e:
        print_error(f"Error: {e}")
        import traceback
        traceback.print_exc()
        return 1

    return 0

def cmd_analyze(args):
    """Analyze code"""
    if not MODULES_AVAILABLE:
        print_error("AI modules not available")
        return 1

    if not os.path.exists(args.file):
        print_error(f"File not found: {args.file}")
        return 1

    print_info(f"Analyzing {args.file}...")

    try:
        with open(args.file, 'r', encoding='utf-8') as f:
            code = f.read()

        analyzer = SmartCodeAnalyzer()
        result = analyzer.analyze(code, args.file)

        if args.format == 'json':
            output = json.dumps(result, indent=2, ensure_ascii=False)
            print(output)
            if args.output:
                with open(args.output, 'w', encoding='utf-8') as f:
                    f.write(output)
        else:
            print()
            print_color("=" * 60, 'header')
            print_color("Analysis Report", 'cyan')
            print_color("=" * 60, 'header')
            print()
            print_color(f"File: {result['filename']}", 'bold')
            print_color(f"Language: {result['language']}", 'blue')
            print_color(f"Valid: {'✅' if result['is_valid'] else '❌'}", 'green' if result['is_valid'] else 'fail')
            print_color(f"Quality Score: {result['quality_score']:.1f}/100", 'green' if result['quality_score'] > 70 else 'warning')
            print()

            print_color("Metrics:", 'cyan')
            for key, value in result['metrics'].items():
                print(f"  {key}: {value}")

            if result['code_smells']:
                print()
                print_color(f"Code Smells ({len(result['code_smells'])}):", 'warning')
                for smell in result['code_smells'][:5]:
                    print(f"  ⚠️  [{smell['severity']}] {smell['type']}: {smell['message']}")

            if result['secrets_detected']:
                print()
                print_color(f"Secrets Detected ({len(result['secrets_detected'])}):", 'fail')
                for secret in result['secrets_detected']:
                    print(f"  🔐 {secret['type']} at line {secret['line']}")

            print()
            print_color("=" * 60, 'header')

            if args.output:
                with open(args.output, 'w', encoding='utf-8') as f:
                    json.dump(result, f, indent=2, ensure_ascii=False)
                print_success(f"Report saved to: {args.output}")

        return 0

    except Exception as e:
        print_error(f"Error: {e}")
        import traceback
        traceback.print_exc()
        return 1

def cmd_scan(args):
    """Scan for vulnerabilities"""
    if not MODULES_AVAILABLE:
        print_error("AI modules not available")
        return 1

    if not os.path.exists(args.file):
        print_error(f"File not found: {args.file}")
        return 1

    print_info(f"Scanning {args.file} for vulnerabilities...")

    try:
        with open(args.file, 'r', encoding='utf-8') as f:
            code = f.read()

        engine = CodeMLEngine()
        result = engine.detect_vulnerabilities(code)

        if args.format == 'json':
            print(json.dumps(result, indent=2, ensure_ascii=False))
        else:
            print()
            print_color("=" * 60, 'header')
            print_color("Security Scan Report", 'cyan')
            print_color("=" * 60, 'header')
            print()

            if result['is_vulnerable']:
                print_color("⚠️  VULNERABILITIES DETECTED", 'fail')
                print()
                for vuln in result['vulnerabilities_found']:
                    severity_color = 'fail' if vuln['severity'] == 'CRITICAL' else 'warning'
                    print_color(f"[{vuln['severity']}] {vuln['type']}", severity_color)
                    print(f"  Description: {vuln['description']}")
                    print(f"  Fix: {vuln['fix']}")
                    print()
            else:
                print_success("✅ No vulnerabilities detected!")

            print_color("=" * 60, 'header')

        return 0 if not result['is_vulnerable'] else 1

    except Exception as e:
        print_error(f"Error: {e}")
        import traceback
        traceback.print_exc()
        return 1

def cmd_stats(args):
    """Show statistics"""
    print_info("Loading statistics...")

    try:
        if MODULES_AVAILABLE:
            db = LearningDatabase()
            stats = db.get_dashboard_stats()
        else:
            stats = {
                "total_generations": 0,
                "total_analyses": 0,
                "total_vulnerabilities": 0,
                "average_quality": 0
            }

        print()
        print_color("=" * 60, 'header')
        print_color("System Statistics", 'cyan')
        print_color("=" * 60, 'header')
        print()
        print_color(f"Total Generations: {stats['total_generations']:,}", 'green')
        print_color(f"Total Analyses: {stats['total_analyses']:,}", 'green')
        print_color(f"Total Vulnerabilities: {stats['total_vulnerabilities']:,}", 'warning')
        print_color(f"Average Quality: {stats['average_quality']:.1f}%", 'green')

        if stats.get('top_languages'):
            print()
            print_color("Top Languages:", 'cyan')
            for lang in stats['top_languages'][:5]:
                print(f"  {lang['language']}: {lang['count']:,}")

        print()
        print_color("=" * 60, 'header')

        return 0

    except Exception as e:
        print_error(f"Error: {e}")
        return 1

def cmd_init(args):
    """Initialize system"""
    print_info("Initializing SAEED AI System...")

    # Create directories
    dirs = ['data', 'models', 'keys', 'logs', 'web/static/css', 'web/static/js']
    for d in dirs:
        Path(d).mkdir(parents=True, exist_ok=True)
        print_success(f"Created directory: {d}")

    # Create .env if not exists
    if not os.path.exists('.env') or args.force:
        secret_key = os.urandom(32).hex()
        with open('.env', 'w') as f:
            f.write(f"JWT_SECRET_KEY={secret_key}\n")
            f.write("FLASK_ENV=development\n")
            f.write("FLASK_DEBUG=1\n")
        print_success("Created .env file")
        print_warning("IMPORTANT: Keep your .env file secure and never commit it!")

    # Initialize database
    if MODULES_AVAILABLE:
        try:
            db = LearningDatabase()
            print_success("Database initialized")
        except Exception as e:
            print_error(f"Database initialization failed: {e}")

    print()
    print_success("System initialized successfully!")
    print_info("Run 'python cli.py server' to start the web server")

    return 0

# ============================================
# Main Entry Point
# ============================================

def main():
    """Main entry point"""
    print(BANNER)

    parser = create_parser()
    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return 0

    commands = {
        'server': cmd_server,
        'generate': cmd_generate,
        'analyze': cmd_analyze,
        'scan': cmd_scan,
        'stats': cmd_stats,
        'init': cmd_init,
        # Add more commands here
    }

    if args.command in commands:
        try:
            return commands[args.command](args)
        except KeyboardInterrupt:
            print()
            print_warning("Operation cancelled by user")
            return 130
        except Exception as e:
            print_error(f"Unexpected error: {e}")
            import traceback
            traceback.print_exc()
            return 1
    else:
        print_error(f"Unknown command: {args.command}")
        return 1

if __name__ == '__main__':
    sys.exit(main())
