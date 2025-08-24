import subprocess
import sys
import os

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/notgub-platform-webapp"

def run_cmd(cmd: list, success_msg: str, fail_msg: str):
    try:
        subprocess.run(cmd, check=True, cwd=PROJECT_ROOT)
        print(f"✅ {success_msg}")
    except subprocess.CalledProcessError as e:
        print(f"❌ {fail_msg}: {e}")
        sys.exit(1)

def migrate(name: str = "init"):
    cmd = ["npx", "prisma", "migrate", "dev", "--name", name]
    run_cmd(cmd, f"Migration '{name}' applied successfully.", "Migration failed")

def generate():
    cmd = ["npx", "prisma", "generate"]
    run_cmd(cmd, "Prisma client generated successfully.", "Generate failed")

def seed():
    cmd = ["npx", "prisma", "db", "seed"]
    run_cmd(cmd, "Database seeded successfully.", "Seed failed")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python script.py migrate <name>")
        print("  python script.py generate")
        print("  python script.py seed")
        sys.exit(1)

    action = sys.argv[1]

    if action == "migrate":
        migration_name = sys.argv[2] if len(sys.argv) > 2 else "init"
        migrate(migration_name)
    elif action == "generate":
        generate()
    elif action == "seed":
        seed()
    else:
        print(f"❌ Unknown action: {action}")
        print("Valid actions: migrate, generate, seed")
        sys.exit(1)