# Delivery review questions

## Databricks and Unity Catalog
Signals: databricks, unity_catalog, spark, catalog, schema, grant, run_as, warehouse
- Which identity runs the job, query or app? Compare its effective permissions with the intended user's scope, including inherited grants and storage access.
- Are row filters, masks and workspace restrictions preserved at the output destination?

## Agent tools and MCP
Signals: mcp, agent, tool, connector, approval, function_call
- What binds each action to the user's approved resource and operation? Check that retrieved content and tool results remain data and cannot grant authority.
- Do retries preserve approval scope and prevent duplicate external writes?

## Identity and data handling
Signals: api, auth, token, tenant, export_data, export_csv, download, secret, trace, log, permission
- Who may access the resource through each changed API or export? Check tenant isolation and the destination of persisted results, logs and traces.
- Verify redaction with synthetic data. Record uncertain deployment settings as open questions.
