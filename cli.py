#!/usr/bin/env python3
"""
Command Line Interface for TMOE Modern
Main entry point for the application

Author: MiniMax Agent
"""

import click
import asyncio
import sys
import os
from pathlib import Path
from typing import Optional

# Add the package to Python path if running from source
sys.path.insert(0, str(Path(__file__).parent.parent))

from tmoe_modern.core.android_detector import AndroidDetector
from tmoe_modern.core.config_manager import ConfigManager
from tmoe_modern.core.container_manager import ContainerManager
from tmoe_modern.ui.rich_tui import RichTUI
from tmoe_modern.ui.touch_interface import TouchInterface


@click.group(invoke_without_command=True)
@click.option('--version', is_flag=True, help='Show version information')
@click.option('--config-dir', type=click.Path(), help='Custom configuration directory')
@click.option('--gui', is_flag=True, help='Start graphical interface')
@click.pass_context
def main(ctx, version, config_dir, gui):
    """TMOE Modern - Terminal Manager Of Environments
    
    Modernized container management system optimized for Android/Termux.
    """
    
    # Ensure context object exists
    ctx.ensure_object(dict)
    
    # Store global options
    ctx.obj['config_dir'] = config_dir
    
    if version:
        from tmoe_modern import __version__, __author__
        click.echo(f"TMOE Modern v{__version__}")
        click.echo(f"Author: {__author__}")
        click.echo("Optimized for Android/Termux environments")
        return
    
    # If no command specified, start TUI
    if ctx.invoked_subcommand is None:
        if gui:
            asyncio.run(start_gui(config_dir))
        else:
            asyncio.run(start_tui(config_dir))


@main.command()
@click.option('--config-dir', type=click.Path(), help='Custom configuration directory')
def tui(config_dir):
    """Start the Terminal User Interface."""
    asyncio.run(start_tui(config_dir))


@main.command()
@click.option('--config-dir', type=click.Path(), help='Custom configuration directory')
def gui(config_dir):
    """Start the Graphical User Interface (TUI with Rich)."""
    asyncio.run(start_gui(config_dir))


@main.group()
@click.pass_context
def container(ctx):
    """Container management commands."""
    pass


@container.command('list')
@click.option('--format', type=click.Choice(['table', 'json', 'simple']), default='table',
              help='Output format')
@click.pass_context
def list_containers(ctx, format):
    """List all containers."""
    
    config_manager = ConfigManager(ctx.obj.get('config_dir'))
    container_manager = ContainerManager(config_manager)
    
    containers = container_manager.list_containers()
    
    if not containers:
        click.echo("No containers found.")
        return
    
    if format == 'json':
        import json
        from dataclasses import asdict
        container_data = [asdict(container) for container in containers]
        click.echo(json.dumps(container_data, indent=2))
    
    elif format == 'simple':
        for container in containers:
            click.echo(f"{container.name} ({container.status})")
    
    else:  # table format
        from rich.console import Console
        from rich.table import Table
        
        console = Console()
        table = Table(title="Containers")
        
        table.add_column("Name", style="cyan")
        table.add_column("Distribution", style="green")
        table.add_column("Status", style="yellow")
        table.add_column("Size (MB)", style="blue")
        table.add_column("Runtime", style="magenta")
        
        for container in containers:
            status_emoji = "🟢" if container.status == 'running' else "🔴"
            table.add_row(
                container.name,
                container.distro,
                f"{status_emoji} {container.status}",
                str(container.size_mb),
                container.runtime
            )
        
        console.print(table)


@container.command('create')
@click.argument('name')
@click.option('--distro', type=click.Choice(['ubuntu', 'debian', 'alpine', 'arch']), 
              default='ubuntu', help='Distribution to install')
@click.option('--version', help='Distribution version')
@click.option('--arch', help='Architecture (auto-detected if not specified)')
@click.option('--runtime', type=click.Choice(['proot', 'chroot', 'systemd-nspawn']),
              help='Container runtime (auto-selected if not specified)')
@click.pass_context
def create_container(ctx, name, distro, version, arch, runtime):
    """Create a new container."""
    
    config_manager = ConfigManager(ctx.obj.get('config_dir'))
    container_manager = ContainerManager(config_manager)
    
    async def create():
        click.echo(f"Creating container '{name}' with {distro}...")
        
        success = await container_manager.create_container(
            name=name,
            distro=distro,
            version=version,
            arch=arch,
            runtime=runtime
        )
        
        if success:
            click.echo(f"✅ Container '{name}' created successfully!")
        else:
            click.echo(f"❌ Failed to create container '{name}'")
            sys.exit(1)
    
    asyncio.run(create())


@container.command('start')
@click.argument('name')
@click.option('--command', '-c', help='Command to execute in container')
@click.pass_context
def start_container(ctx, name, command):
    """Start a container."""
    
    config_manager = ConfigManager(ctx.obj.get('config_dir'))
    container_manager = ContainerManager(config_manager)
    
    click.echo(f"Starting container '{name}'...")
    
    success = container_manager.start_container(name, command)
    
    if success:
        if not command:
            click.echo(f"✅ Container '{name}' started successfully!")
    else:
        click.echo(f"❌ Failed to start container '{name}'")
        sys.exit(1)


@container.command('stop')
@click.argument('name')
@click.pass_context
def stop_container(ctx, name):
    """Stop a running container."""
    
    config_manager = ConfigManager(ctx.obj.get('config_dir'))
    container_manager = ContainerManager(config_manager)
    
    click.echo(f"Stopping container '{name}'...")
    
    success = container_manager.stop_container(name)
    
    if success:
        click.echo(f"✅ Container '{name}' stopped successfully!")
    else:
        click.echo(f"❌ Failed to stop container '{name}'")
        sys.exit(1)


@container.command('delete')
@click.argument('name')
@click.option('--force', is_flag=True, help='Force deletion of running container')
@click.pass_context
def delete_container(ctx, name, force):
    """Delete a container."""
    
    config_manager = ConfigManager(ctx.obj.get('config_dir'))
    container_manager = ContainerManager(config_manager)
    
    # Confirm deletion
    if not click.confirm(f"Delete container '{name}'? This cannot be undone."):
        click.echo("Deletion cancelled.")
        return
    
    click.echo(f"Deleting container '{name}'...")
    
    success = container_manager.delete_container(name, force=force)
    
    if success:
        click.echo(f"✅ Container '{name}' deleted successfully!")
    else:
        click.echo(f"❌ Failed to delete container '{name}'")
        sys.exit(1)


@container.command('info')
@click.argument('name')
@click.pass_context
def container_info(ctx, name):
    """Show detailed container information."""
    
    config_manager = ConfigManager(ctx.obj.get('config_dir'))
    container_manager = ContainerManager(config_manager)
    
    container = container_manager.get_container_info(name)
    
    if not container:
        click.echo(f"❌ Container '{name}' not found")
        sys.exit(1)
    
    from rich.console import Console
    from rich.table import Table
    from rich.panel import Panel
    
    console = Console()
    
    # Container details
    table = Table(show_header=False, box=None)
    table.add_column("Property", style="cyan")
    table.add_column("Value", style="white")
    
    table.add_row("Name", container.name)
    table.add_row("Distribution", container.distro)
    table.add_row("Architecture", container.arch)
    table.add_row("Status", container.status)
    table.add_row("Runtime", container.runtime)
    table.add_row("Size", f"{container.size_mb} MB")
    table.add_row("Created", container.created[:19].replace('T', ' '))
    table.add_row("Path", container.path)
    
    panel = Panel(table, title=f"Container: {name}", border_style="green")
    console.print(panel)
    
    # Running processes
    if container.processes:
        console.print("\n[bold cyan]Running Processes:[/bold cyan]")
        for process in container.processes:
            console.print(f"  • {process}")


@container.command('cleanup')
@click.pass_context
def cleanup_containers(ctx):
    """Clean up containers and free space."""
    
    config_manager = ConfigManager(ctx.obj.get('config_dir'))
    container_manager = ContainerManager(config_manager)
    
    click.echo("🧹 Cleaning up containers...")
    
    stats = container_manager.cleanup_containers()
    
    click.echo(f"✅ Cleanup completed:")
    click.echo(f"  • Cleaned containers: {stats['cleaned_containers']}")
    click.echo(f"  • Removed orphans: {stats['removed_orphans']}")
    click.echo(f"  • Freed space: {stats['freed_space_mb']} MB")


@main.group()
@click.pass_context
def config(ctx):
    """Configuration management commands."""
    pass


@config.command('show')
@click.option('--key', help='Show specific configuration key')
@click.pass_context
def show_config(ctx, key):
    """Show current configuration."""
    
    config_manager = ConfigManager(ctx.obj.get('config_dir'))
    
    if key:
        value = config_manager.get(key)
        if value is not None:
            click.echo(f"{key}: {value}")
        else:
            click.echo(f"Configuration key '{key}' not found")
    else:
        # Show all configuration
        from rich.console import Console
        from rich.tree import Tree
        from dataclasses import asdict
        
        console = Console()
        tree = Tree("[bold cyan]TMOE Configuration[/bold cyan]")
        
        config_dict = asdict(config_manager.config)
        
        def add_dict_to_tree(parent, data, prefix=""):
            for key, value in data.items():
                if isinstance(value, dict):
                    branch = parent.add(f"[yellow]{key}[/yellow]")
                    add_dict_to_tree(branch, value, f"{prefix}{key}.")
                else:
                    parent.add(f"[green]{key}[/green]: [white]{value}[/white]")
        
        add_dict_to_tree(tree, config_dict)
        console.print(tree)


@config.command('set')
@click.argument('key')
@click.argument('value')
@click.pass_context
def set_config(ctx, key, value):
    """Set configuration value."""
    
    config_manager = ConfigManager(ctx.obj.get('config_dir'))
    
    # Try to parse value as appropriate type
    if value.lower() in ['true', 'false']:
        value = value.lower() == 'true'
    elif value.isdigit():
        value = int(value)
    elif value.replace('.', '').isdigit():
        value = float(value)
    
    if config_manager.set(key, value):
        config_manager.save_config()
        click.echo(f"✅ Configuration updated: {key} = {value}")
    else:
        click.echo(f"❌ Failed to set configuration key '{key}'")
        sys.exit(1)


@config.command('reset')
@click.pass_context
def reset_config(ctx):
    """Reset configuration to defaults."""
    
    if not click.confirm("Reset all configuration to defaults? This cannot be undone."):
        click.echo("Reset cancelled.")
        return
    
    config_manager = ConfigManager(ctx.obj.get('config_dir'))
    
    if config_manager.reset_to_defaults():
        click.echo("✅ Configuration reset to defaults")
    else:
        click.echo("❌ Failed to reset configuration")
        sys.exit(1)


@main.command()
@click.pass_context
def info(ctx):
    """Show system and environment information."""
    
    android_detector = AndroidDetector()
    config_manager = ConfigManager(ctx.obj.get('config_dir'))
    
    from rich.console import Console
    from rich.panel import Panel
    from rich.table import Table
    from rich.columns import Columns
    
    console = Console()
    
    # System information
    sys_table = Table(show_header=False, box=None)
    sys_table.add_column("Property", style="cyan")
    sys_table.add_column("Value", style="white")
    
    if android_detector.is_android:
        device_info = android_detector.device_info
        sys_table.add_row("Platform", "Android")
        sys_table.add_row("Device", device_info.get('device_model', 'Unknown'))
        sys_table.add_row("Android Version", device_info.get('android_version', 'Unknown'))
        sys_table.add_row("API Level", device_info.get('api_level', 'Unknown'))
        sys_table.add_row("Architecture", device_info.get('arch', 'Unknown'))
        
        memory_gb = device_info.get('memory_total', 0) / (1024**3)
        if memory_gb > 0:
            sys_table.add_row("Memory", f"{memory_gb:.1f} GB")
    else:
        sys_table.add_row("Platform", "Linux Desktop")
        sys_table.add_row("Architecture", android_detector.device_info.get('arch', 'Unknown'))
    
    sys_panel = Panel(sys_table, title="🖥️ System Information", border_style="blue")
    
    # Termux information
    if android_detector.is_termux:
        termux_info = android_detector.termux_info
        termux_table = Table(show_header=False, box=None)
        termux_table.add_column("Feature", style="cyan")
        termux_table.add_column("Status", style="white")
        
        termux_table.add_row("Version", termux_info.get('version', 'Unknown'))
        termux_table.add_row("Storage Access", "✅ Yes" if termux_info.get('storage_permission') else "❌ No")
        termux_table.add_row("Wake Lock", "✅ Available" if termux_info.get('wake_lock_available') else "❌ Not Available")
        termux_table.add_row("API Support", "✅ Yes" if termux_info.get('api_available') else "❌ No")
        
        termux_panel = Panel(termux_table, title="🏠 Termux Environment", border_style="green")
        console.print(Columns([sys_panel, termux_panel]))
    else:
        console.print(sys_panel)
    
    # Configuration information
    env_info = config_manager.get_environment_info()
    config_table = Table(show_header=False, box=None)
    config_table.add_column("Setting", style="cyan")
    config_table.add_column("Value", style="white")
    
    config_table.add_row("Config Directory", str(Path(env_info['config_dir']).name))
    config_table.add_row("Data Directory", str(Path(env_info['data_dir']).name))
    config_table.add_row("Theme", config_manager.get('ui.theme', 'default'))
    config_table.add_row("Touch Mode", "✅ Enabled" if config_manager.get('ui.touch_mode') else "❌ Disabled")
    config_table.add_row("Default Runtime", config_manager.get('containers.default_runtime', 'proot'))
    
    config_panel = Panel(config_table, title="⚙️ Configuration", border_style="yellow")
    console.print("\n")
    console.print(config_panel)


@main.command()
@click.option('--legacy-path', type=click.Path(exists=True), 
              help='Path to legacy TMOE installation')
@click.pass_context
def migrate(ctx, legacy_path):
    """Migrate from legacy TMOE installation."""
    
    config_manager = ConfigManager(ctx.obj.get('config_dir'))
    
    if legacy_path:
        click.echo(f"Migrating from legacy installation at: {legacy_path}")
        
        if config_manager.import_legacy_config(legacy_path):
            click.echo("✅ Migration completed successfully!")
        else:
            click.echo("❌ Migration failed")
            sys.exit(1)
    else:
        # Auto-detect legacy installation
        legacy_paths = [
            '/usr/local/etc/tmoe-linux',
            os.path.expanduser('~/.local/share/tmoe-linux'),
            os.path.expanduser('~/.config/tmoe-linux'),
        ]
        
        found_legacy = False
        for path in legacy_paths:
            if os.path.exists(path):
                click.echo(f"Found legacy installation at: {path}")
                if click.confirm(f"Migrate from {path}?"):
                    if config_manager.import_legacy_config(path):
                        click.echo("✅ Migration completed successfully!")
                        found_legacy = True
                        break
                    else:
                        click.echo("❌ Migration failed")
        
        if not found_legacy:
            click.echo("No legacy TMOE installation found.")


async def start_tui(config_dir: Optional[str] = None):
    """Start the Terminal User Interface."""
    
    try:
        # Initialize TUI
        tui = RichTUI()
        if config_dir:
            tui.config_manager = ConfigManager(Path(config_dir))
        
        # Run TUI
        await tui.run()
        
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
    except Exception as e:
        print(f"❌ Error starting TUI: {e}")
        sys.exit(1)


async def start_gui(config_dir: Optional[str] = None):
    """Start the Graphical User Interface (Rich TUI)."""
    
    # For now, GUI is the same as TUI (Rich-based)
    await start_tui(config_dir)


if __name__ == '__main__':
    main()
