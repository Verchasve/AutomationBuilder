# Customer Service Notification Workflow (n8n)

This project contains an n8n workflow designed to route customer service notifications to Microsoft Teams, Outlook, and Gmail based on dynamic user preferences defined in the event payload.

## Features
- **Webhook Trigger**: Accepts `POST` requests with event details and routing preferences.
- **Dynamic Routing**: Sends notifications to any combination of Teams, Outlook, and Gmail based on boolean flags in the payload.
- **Data Normalization**: Ensures consistent data structure before processing.
- **Error Handling**: Captures workflow execution errors (placeholder: configured to log to a system like Google Sheets, can be swapped for simple console log or other alert).

## Setup Instructions

### 1. Import Workflow
1.  Open your n8n instance editor.
2.  Click on the menu in the top right corner.
3.  Select **Import from File**.
4.  Upload the `workflow.json` file provided in this repository.

### 2. Configure Credentials
The Nodes in the workflow are templates. You must connect them to your actual accounts:

-   **Microsoft Teams**:
    -   Double-click the "Microsoft Teams" node.
    -   Select or Create a new Credential.
    -   You may need to provide a Webhook URL if using "Incoming Webhook" or OAuth2 credentials if using the Graph API.
    -   *Note: The JSON is set up for a generic Teams node, check if you want to use the specific "Microsoft Teams" node or a generic HTTP Request to a Webhook URL.*

-   **Outlook**:
    -   Double-click the "Outlook" node.
    -   Create "Microsoft Outlook OAuth2 API" credentials.
    -   Follow n8n's guide to set up an App in Azure Portal to get Client ID and Secret.

-   **Gmail**:
    -   Double-click the "Gmail" node.
    -   Create "Gmail OAuth2" credentials.
    -   Follow n8n's guide to set up a project in Google Cloud Console.

### 3. Activate Workflow
1.  Once credentials are set, toggle the **Active** switch to `true` (top right).
2.  Your Webhook URL will be available. For testing, use the "Test URL"; for production, use the "Production URL".

## Usage / API Contract

Send a `POST` request to the Webhook URL with the following JSON body:

```json
{
  "eventType": "ticket_created",
  "ticketId": "T-12345",
  "message": "A new high-priority ticket has been created.",
  "recipientEmail": "user@example.com",
  "preferences": {
    "notifyTeams": true,
    "notifyOutlook": true,
    "notifyGmail": false
  }
}
```

### Fields
-   `eventType`: String (e.g., "ticket_created", "ticket_updated")
-   `ticketId`: String (unique identifier)
-   `message`: String (the core notification text)
-   `recipientEmail`: String (target email address for Outlook/Gmail)
-   `preferences`: Object
    -   `notifyTeams`: Boolean
    -   `notifyOutlook`: Boolean
    -   `notifyGmail`: Boolean

## Error Handling
The workflow includes an "Error Trigger" node.
-   By default, it is connected to a "Log Error" node (configured as a Google Sheets placeholder).
-   You typically need to create a *separate* Error Workflow in n8n and set it as the "Error Workflow" in the main workflow's settings.
-   However, for simplicity in this template, the Error Trigger is visualized here. In production n8n v1.0+, verify if you prefer the **Settings -> Error Workflow** approach.

## Dependencies
-   **n8n**: Version 0.200.0 or higher recommended.
-   **Node.js**: Version 20.19.0 or higher is required for n8n v2.0+. Since you are likely running the latest version via `npx`, ensure your environment meets this requirement.

## Troubleshooting

### "File is not defined" or "command start not found"
If you encounter these errors when running `npx n8n`:
1.  **Check Node.js Version**: Run `node -v`. n8n requires Node.js >= 20.19. If you are on Node 18 or older, you must upgrade.
2.  **Clear Cache**: Try running `npx -y n8n@latest` to ensure you are downloading the full binary.
3.  **Run with Specific Version**: If you cannot upgrade Node.js, try running a compatible version: `npx n8n@1.70.0` (Verify compatibility first).

