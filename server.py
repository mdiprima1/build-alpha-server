#!/usr/bin/env python3
"""CLI tool for managing the Build Alpha Windows Server EC2 instance."""

import argparse
import subprocess
import sys
from pathlib import Path

from config import AWS_REGION, INSTANCE_ID, ELASTIC_IP, KEY_PAIR_PATH


def run_aws_command(args: list[str]) -> str:
    """Run an AWS CLI command and return the output."""
    cmd = ["aws"] + args + ["--region", AWS_REGION]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Error: {result.stderr}", file=sys.stderr)
        sys.exit(1)
    return result.stdout.strip()


def start_instance() -> None:
    """Start the Build Alpha server."""
    print(f"Starting instance {INSTANCE_ID}...")
    run_aws_command(["ec2", "start-instances", "--instance-ids", INSTANCE_ID])
    print("Instance start initiated.")
    print(f"Connect via RDP to: {ELASTIC_IP}")
    print("\nWait a few minutes for Windows to fully boot before connecting.")


def stop_instance() -> None:
    """Stop the Build Alpha server."""
    print(f"Stopping instance {INSTANCE_ID}...")
    run_aws_command(["ec2", "stop-instances", "--instance-ids", INSTANCE_ID])
    print("Instance stop initiated.")
    print("Note: Elastic IP remains associated and will not change.")


def get_status() -> None:
    """Get the current status of the Build Alpha server."""
    output = run_aws_command([
        "ec2", "describe-instances",
        "--instance-ids", INSTANCE_ID,
        "--query", "Reservations[0].Instances[0].State.Name",
        "--output", "text"
    ])
    print(f"Instance Status: {output}")
    print(f"Elastic IP: {ELASTIC_IP}")

    if output == "running":
        print("\nServer is running and ready for RDP connection.")
    elif output == "stopped":
        print("\nServer is stopped. Run 'python server.py start' to start it.")
    elif output == "pending":
        print("\nServer is starting up. Please wait...")
    elif output == "stopping":
        print("\nServer is shutting down. Please wait...")


def get_password() -> None:
    """Retrieve the Windows administrator password."""
    key_path = Path(__file__).parent / KEY_PAIR_PATH

    if not key_path.exists():
        print(f"Error: Key file not found at {key_path}", file=sys.stderr)
        print("Make sure build-alpha-key.pem is in the same directory as this script.")
        sys.exit(1)

    print("Retrieving Windows administrator password...")
    print("Note: Password may not be available for ~4 minutes after first launch.\n")

    output = run_aws_command([
        "ec2", "get-password-data",
        "--instance-id", INSTANCE_ID,
        "--priv-launch-key", str(key_path),
        "--query", "PasswordData",
        "--output", "text"
    ])

    if output and output != "None":
        print("=" * 50)
        print("Windows Administrator Credentials")
        print("=" * 50)
        print(f"Host:     {ELASTIC_IP}")
        print(f"Username: Administrator")
        print(f"Password: {output}")
        print("=" * 50)
    else:
        print("Password not yet available.")
        print("For a new instance, wait ~4 minutes after launch and try again.")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Manage the Build Alpha Windows Server EC2 instance",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python server.py start      Start the server
  python server.py stop       Stop the server
  python server.py status     Check server status
  python server.py password   Get Windows admin password
        """
    )

    parser.add_argument(
        "command",
        choices=["start", "stop", "status", "password"],
        help="Command to execute"
    )

    args = parser.parse_args()

    commands = {
        "start": start_instance,
        "stop": stop_instance,
        "status": get_status,
        "password": get_password,
    }

    commands[args.command]()


if __name__ == "__main__":
    main()
