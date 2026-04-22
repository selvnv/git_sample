import click
import subprocess
import platform

@click.group(name="tool")
def cli():
    pass


@cli.command(name="ping")
@click.option(
    "--host",
    "-h",
    nargs=1,
    required=True
)
def ping(host):
    system = platform.system().lower()

    if system == "windows":
        cmd = ['ping', '-n', '2', host]
        encoding = 'cp866'
    elif system == "linux":
        cmd = ['ping', '-c', '2', host]
        encoding = 'utf-8'
    else:
        click.echo("Unsupported OS", err=True)
        return False

    result = subprocess.run(
        cmd, capture_output=True, encoding=encoding
    )

    click.echo(result.stdout)

    return result.returncode == 0


if __name__ == "__main__":
    exec()
