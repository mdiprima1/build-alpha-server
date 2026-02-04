# Build Alpha Server

AWS EC2 Windows Server instance for running Build Alpha software.

## Purpose

This server is intended to be run **on-demand only** - start it when you need to use Build Alpha software, and stop it when you're done. This approach minimizes costs while maintaining a static IP address for license authorization.

**Typical workflow:**
1. Start the server before using Build Alpha
2. Connect via RDP and run your analysis
3. Stop the server when finished

## Important Information

### Elastic IP (Static - Never Changes)
```
16.58.175.57
```
> This is the IP address provided to David at Build Alpha for license authorization.

### Windows Login Credentials
```
Host:     16.58.175.57
Username: Administrator
Password: aJ9Ip=9U$Jg@Z=%@HDikNvsE(=.urqfO
```

### Server Specifications
| Property | Value |
|----------|-------|
| Instance Type | t3.xlarge (4 vCPU, 16 GB RAM) |
| Operating System | Windows Server 2022 |
| Storage | 100 GB gp3 SSD |
| Region | us-east-2 (Ohio) |
| Instance ID | `i-003bd4d8ce1b9c02d` |

## How to Access the Server

### Step 1: Start the Server

```bash
cd /Users/marcodiprima/PycharmProjects/build-alpha-server
python server.py start
```

Wait 2-3 minutes for Windows to fully boot.

### Step 2: Connect via RDP

#### On macOS

**Option A: Microsoft Remote Desktop (Recommended)**
1. Install "Microsoft Remote Desktop" from the App Store
2. Click "Add PC"
3. Enter `16.58.175.57` as the PC name
4. Connect and enter the credentials above

**Option B: Quick connect via Terminal**
```bash
open rdp://16.58.175.57
```

#### On Windows
```cmd
mstsc /v:16.58.175.57
```
Or search for "Remote Desktop Connection" and enter `16.58.175.57`.

### Step 3: Stop the Server When Done

**Important:** Always stop the server when you're finished to save costs.

```bash
python server.py stop
```

## CLI Commands Reference

```bash
cd /Users/marcodiprima/PycharmProjects/build-alpha-server

# Check if server is running or stopped
python server.py status

# Start the server
python server.py start

# Stop the server (do this when done!)
python server.py stop

# Retrieve Windows password (if you forget it)
python server.py password
```

## Cost Estimates

### Why Stop the Server?

| State | Cost |
|-------|------|
| **Running** | ~$0.18/hour (~$130/month if always on) |
| **Stopped** | ~$0.016/hour (~$12/month) |

The Elastic IP remains attached even when stopped, so your IP address never changes.

### Monthly Cost Examples

| Usage Pattern | Estimated Cost |
|---------------|----------------|
| Always running | ~$130/month |
| 4 hours/day, weekdays | ~$25/month |
| 2 hours/day, weekdays | ~$18/month |
| Stopped (storage only) | ~$12/month |

## AWS Resources

| Resource | ID/Name |
|----------|---------|
| EC2 Instance | `i-003bd4d8ce1b9c02d` |
| Key Pair | `build-alpha-key` |
| Security Group | `sg-0806844c042751eed` (build-alpha-sg) |
| Elastic IP | `16.58.175.57` (eipalloc-0b4f56ac82093341a) |

## Security

RDP access (port 3389) is restricted to your IP address: `174.72.84.229`

### If Your IP Address Changes

Your home/office IP may change. If you can't connect via RDP:

1. Find your current IP:
   ```bash
   curl -s https://api.ipify.org
   ```

2. Update the security group:
   ```bash
   # Remove old IP (replace 174.72.84.229 with the old IP)
   aws ec2 revoke-security-group-ingress --region us-east-2 \
     --group-id sg-0806844c042751eed \
     --protocol tcp --port 3389 --cidr 174.72.84.229/32

   # Add your new IP (replace NEW_IP with your current IP)
   aws ec2 authorize-security-group-ingress --region us-east-2 \
     --group-id sg-0806844c042751eed \
     --protocol tcp --port 3389 --cidr NEW_IP/32
   ```

## Troubleshooting

### Can't connect via RDP
1. Check server is running: `python server.py status`
2. Check your IP hasn't changed (see Security section above)
3. Wait 2-3 minutes after starting for Windows to fully boot

### Forgot the password
```bash
python server.py password
```

### Server won't start
Check AWS Console for service issues or account limits.

## Files in This Repository

| File | Description |
|------|-------------|
| `server.py` | CLI tool for managing the server |
| `config.py` | AWS resource IDs and configuration |
| `build-alpha-key.pem` | SSH key for password decryption (not in git) |
