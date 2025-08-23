import subprocess
import sys
import os

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/notgub-platform-webapp"

def run_migration(name: str = "init"):
    try:
        cmd = ["npx", "prisma", "migrate", "dev", "--name", name]
        subprocess.run(cmd, check=True, cwd=PROJECT_ROOT)
        print(f"✅ Migration '{name}' applied successfully.")
    except subprocess.CalledProcessError as e:
        print(f"❌ Migration failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    migration_name = sys.argv[1] if len(sys.argv) > 1 else "init"
    run_migration(migration_name)