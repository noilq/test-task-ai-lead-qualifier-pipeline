# AI Lead Qualifier Pipeline

## How to run

### 1. Supabase setup
1. Create project in SupaBase (https://supabase.com/)
2. Run the following SQL query in the SQL Editor to create a table
   ```sql
   create table leads (
     id uuid default gen_random_uuid() primary key,
     created_at timestamptz default now(),
     sender_name text,
     company_name text,
     original_message text,
     score int,
     category text,
     analysis text,
     is_spam boolean
   );
3. Disable RLS for the `leads` table (for testing purposes) or create a policy for INSERT operations.

### 2. Docker setup
1. Create .env in the project`s root directory
    ```
    SUPABASE_URL="your supabase url"
    SUPABASE_KEY="your supabase key"
    N8N_WEBHOOK_URL="your production webhook url from n8n"  
2. Build and run Docker container
    ```bash
    docker-compose up --build

The API will be available at http://localhost:8000

### 3. n8n setup
1. Import the workflow.json file into your n8n

2. Enter your API key in the OpenAI node

3. In the HTTP Request (Callback) node make sure the URL is set to your FastAPI URL

4. Click Publish

### 4. Start sending leads

1. Install dependencies
    ```bash
    pip install requests python-dotenv

2. Run script
    ```bash
    py scripts/lead_sender.py