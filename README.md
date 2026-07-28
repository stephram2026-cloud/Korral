# Korral StoreLink MCP Server

## Overview

This project implements a **Model Context Protocol (MCP) server** that enables AI agents to interact with Korral's StoreLink inventory management system. The server provides a small, task-oriented interface for category buyers to monitor inventory, analyze sales trends, and create replenishment orders.

The implementation uses a mocked StoreLink backend to demonstrate the MCP integration while keeping the focus on tool design, observability, deployment, and operational concerns.

---

## MCP Tools

The server intentionally exposes **business-oriented tools** instead of directly mirroring the underlying REST API.

### analyze_inventory

Analyzes inventory levels for one SKU across one or more stores.

**Input**

- SKU
- Store IDs
- Replenishment threshold

**Output**

- Current inventory
- Last 24-hour sales
- Inventory gap
- Replenishment recommendation
- Created replenishment order (if applicable)

---

### create_replenishment

Creates a replenishment order for a store.

Returns:

- Order ID
- Status
- Quantity
- Timestamp

---

### get_store

Returns store information.

---

### get_supplier

Returns supplier information including lead time.

---

### get_sku

Returns SKU metadata including:

- Name
- Category
- Supplier

---

### Observability

Two separate logs are maintained.

**Technical Log**

Designed for engineers troubleshooting production issues.

Contains:

- Tool execution
- Store ID
- SKU
- Processing status
- Errors

**Audit Log**

Designed for business users.

Contains:

- Inventory checks
- Sales analysis
- Replenishment decisions
- Created orders

This separation avoids exposing technical implementation details to end users.

---



## Running the Project

### Install dependencies

```bash
pip install -r requirements.txt
```

---

### Configure environment

Create a `.env` file.

Example:

```text
STORE_47_KEY=example_key_47
STORE_102_KEY=example_key_102
```

---

### Start the MCP server

```bash
python -m app.server
```
---

## Logging

Application logs:

```
logs/app.log
```

Buyer audit logs:

```
logs/audit.log
```

---

## Docker

Build the image

```bash
docker build -t mcp-korral .
```

Run

```bash
docker run --env-file .env mcp-korral
```

---

## Assumptions

- StoreLink endpoints are mocked.
- Inventory and POS data are stored in memory.
- One API key exists per store.
- Replenishment quantity is based on the inventory gap.
- The implementation prioritizes agent usability over exposing every StoreLink endpoint.

---
## Technologies

- Python 3.11
- FastMCP
- Pydantic
- python-dotenv
- pytest
- Docker
 was created as part of a technical assessment for a Forward Deployed Engineer position.