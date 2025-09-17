import typer
from rich.console import Console
from cleancache.core.scanner import calculate_size
from cleancache.core.cleaner import clean_folder

app = typer.Typer()
console = Console()

@app.command()
def scan(path: str = typer.Argument(..., help="Folder yang ingin di-scan")):
    """Scan folder cache dan tampilkan total ukuran."""
    total_size = calculate_size(path)
    console.print(f"[green]Found cache:[/green] {total_size/1024/1024:.2f} MB in {path}")

@app.command()
def clean(path: str = typer.Argument(..., help="Folder cache yang ingin dihapus")):
    """Hapus semua isi folder cache."""
    before_size = clean_folder(path)
    console.print(f"[bold green]Cache cleaned successfully![/bold green]")
    console.print(f"Before: {before_size/1024/1024:.2f} MB")

if __name__ == "__main__":
    app()
