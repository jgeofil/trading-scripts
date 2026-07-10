import subprocess
from pathlib import Path

def test_synthetic_runs_successfully():
    """Verify that the synthetic backtest script runs and completes with exit code 0."""
    project_root = Path(__file__).resolve().parents[1]
    script_path = project_root / "data" / "synthetic.py"
    python_bin = project_root / ".venv" / "bin" / "python"
    
    # Run the script as a subprocess using the virtual environment's python
    result = subprocess.run(
        [str(python_bin), str(script_path)],
        capture_output=True,
        text=True,
        cwd=str(project_root)
    )
    
    assert result.returncode == 0, f"Script failed with exit code {result.returncode}. Output:\n{result.stdout}\nError:\n{result.stderr}"
