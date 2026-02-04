# Build Alpha Server

Manages an AWS EC2 Windows Server instance for running Build Alpha software.

## Server Information

| Property | Value |
|----------|-------|
| **Elastic IP** | `16.58.175.57` |
| **Instance ID** | `i-003bd4d8ce1b9c02d` |
| **Instance Type** | t3.xlarge (4 vCPU, 16 GB RAM) |
| **Operating System** | Windows Server 2022 |
| **Region** | us-east-2 (Ohio) |
| **Storage** | 100 GB gp3 SSD |

> **For Build Alpha License Authorization**: Provide `16.58.175.57` to David at Build Alpha. This IP is static and will not change.

## Quick Start

### Prerequisites

- Python 3.10+
- AWS CLI configured with appropriate credentials
- The `build-alpha-key.pem` file in this directory (not committed to git)

### Commands

```bash
# Check server status
python server.py status

# Start the server
python server.py start

# Stop the server
python server.py stop

# Get Windows administrator password
python server.py password
```

## Connecting via RDP

1. Start the server: `python server.py start`
2. Wait 2-3 minutes for Windows to fully boot
3. Get the password: `python server.py password`
4. Connect via RDP:
   - **Host**: `16.58.175.57`
   - **Username**: `Administrator`
   - **Password**: (from step 3)

### macOS RDP Client

Use Microsoft Remote Desktop from the App Store, or:

```bash
open rdp://16.58.175.57
```

### Windows RDP Client

```cmd
mstsc /v:16.58.175.57
```

## Cost Estimates

### Running Costs (per hour)

| Resource | Hourly Cost |
|----------|-------------|
| t3.xlarge instance | ~$0.1664 |
| 100 GB gp3 storage | ~$0.011 |
| Elastic IP (attached) | $0.00 |
| **Total** | **~$0.18/hour** |

### Stopped Costs (per hour)

| Resource | Hourly Cost |
|----------|-------------|
| t3.xlarge instance | $0.00 |
| 100 GB gp3 storage | ~$0.011 |
| Elastic IP (attached to stopped instance) | $0.005 |
| **Total** | **~$0.016/hour (~$11.50/month)** |

### Monthly Estimates

| Usage Pattern | Estimated Monthly Cost |
|---------------|------------------------|
| Always running | ~$130/month |
| 8 hours/day, weekdays only | ~$40/month |
| Always stopped (storage only) | ~$12/month |

> **Tip**: Stop the server when not in use to save costs. The Elastic IP remains attached and won't change.

## AWS Resources

| Resource | ID/Name |
|----------|---------|
| EC2 Instance | `i-003bd4d8ce1b9c02d` |
| Key Pair | `build-alpha-key` |
| Security Group | `sg-0806844c042751eed` (build-alpha-sg) |
| Elastic IP | `16.58.175.57` (eipalloc-0b4f56ac82093341a) |

## Security Notes

- RDP access (port 3389) is restricted to your IP address only
- The `.pem` key file is excluded from git via `.gitignore`
- To update the allowed IP address:

```bash
# Remove old rule (replace OLD_IP with previous IP)
aws ec2 revoke-security-group-ingress --region us-east-2 \
  --group-id sg-0806844c042751eed \
  --protocol tcp --port 3389 --cidr OLD_IP/32

# Add new rule (replace NEW_IP with your current IP)
aws ec2 authorize-security-group-ingress --region us-east-2 \
  --group-id sg-0806844c042751eed \
  --protocol tcp --port 3389 --cidr NEW_IP/32
```

To find your current public IP:
```bash
curl -s https://api.ipify.org
```

## Troubleshooting

### Password not available

The Windows password takes ~4 minutes to become available after first launch. Wait and try again.

### Cannot connect via RDP

1. Verify the server is running: `python server.py status`
2. Check your public IP hasn't changed: `curl -s https://api.ipify.org`
3. Update security group if IP changed (see Security Notes above)

### Instance won't start

Check AWS service health and your account limits in the AWS Console.
