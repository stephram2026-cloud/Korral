# Korral StoreLink MCP Server Deployment Guide

## Overview

This document describes how the Korral StoreLink MCP Server is deployed, operated, and maintained within Korral's environment.

The solution is designed to satisfy the following customer requirements:

- StoreLink is **not accessible from the public Internet**.
- **Customer data must never leave Korral's GCP tenancy.**
- Duvo will deliver frequent application updates after production rollout.

---

# Deployment Architecture

The MCP server is deployed **inside Korral's private GCP environment**, ensuring that all communication with StoreLink remains on Korral's internal network.

No customer inventory, sales, or replenishment data leaves the customer's infrastructure.

---

# Deployment Process

## 1. Build

Duvo builds a Docker image from the application source.

```bash
docker build -t korral-mcp .
```

---

## 2. Image Distribution

The Docker image is delivered to Korral through the agreed deployment process.

Possible options include:

- Private container registry
- Secure image transfer
- Customer-managed artifact repository

The image is never deployed to public infrastructure.

---

## 3. Deployment

Korral deploys the container into its private GCP environment.

The container must have:

- Network access to StoreLink
- Access to environment variables or a secrets manager
- Access to persistent log storage (if required)

---

# Runtime Configuration

Configuration is provided through environment variables.

Example:

```text
STORE_47_KEY=xxxxxxxx
STORE_102_KEY=xxxxxxxx
```

# API Key Rotation

Korral rotates StoreLink API keys weekly.

The server handles rotation safely.


# Missing Credentials

If an agent requests a store for which no credentials are configured:

- The request is rejected.
- No StoreLink request is sent.
- A structured error message is returned.
- The event is written to the application log.

Example:

```json
{
  "status": "error",
  "message": "No credentials configured for store 88.",
  "action": "Contact Korral IT to provision credentials."
}
```

---

# Logging and Observability

Two independent logs are maintained.

## Technical Log

Location:

```
logs/app.log
```

Contains:

- Tool execution
- Authentication events
- Errors
- Retry attempts
- Processing status
- Debug information

Audience:

- Forward Deployed Engineers
- Platform Engineers

---

## Buyer Audit Log

Location:

```
logs/audit.log
```

Contains:

- Inventory checks
- Sales analysis
- Replenishment decisions
- Created orders

Audience:

- Korral Category Buyers
- Operations Teams

---

# Ownership

## Duvo

Responsible for:

- MCP server source code
- Feature development
- Bug fixes
- Docker image creation
- Documentation

---

## Korral

Responsible for:

- Hosting infrastructure
- StoreLink availability
- Secret management
- Network configuration
- Container deployment
- Monitoring and backups

