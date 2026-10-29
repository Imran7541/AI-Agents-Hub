# A2A & A2UI v0.9 Reference Implementation Snippets

## 1. Connecting Remote A2A Agents (Google ADK)
```python
# Direct Endpoint Instantiation
billing_specialist = RemoteA2aAgent(
    name="billing_agent",
    endpoint="https://api.vendor.com/v1/billing/a2a",
)

# Indirect Discovery via GCP Agent Registry
registry = AgentRegistry(project_id=project_id, location=location)
agent_name = f"projects/{project_id}/locations/{location}/agents/YOUR_AGENT_ID"
my_remote_agent = registry.get_remote_a2a_agent(agent_name=agent_name)
```

## 2. A2UI v0.9 Declarative Message Structure
```json
{
  "version": "v0.9",
  "updateComponents": {
    "surfaceId": "main",
    "components": [
      {"id": "root", "component": "Column", "children": ["title", "summary", "export"]},
      {"id": "title", "component": "Text", "text": "Q4 Sales", "variant": "h1"},
      {"id": "summary", "component": "Text", "text": "Revenue grew 12% QoQ"},
      {"id": "export", "component": "Button", "child": "export-label", "action": {"event": {"name": "export_csv"}}},
      {"id": "export-label", "component": "Text", "text": "Export CSV"}
    ]
  }
}
```

## 3. Hybrid Data + A2UI Output Pattern
```json
{
  "data": {"sales": [{"region": "APAC", "revenue": 120000}]},
  "ui": {
    "version": "v0.9",
    "updateComponents": {"surfaceId": "main", "components": []}
  },
  "ui_available": true
}
```
