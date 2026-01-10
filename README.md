# Tessie to TeslaMate Converter

This script extracts data from the Tessie API and formats it for import into TeslaMate.

## Prerequisites

- Python 3.8+
- PostgreSQL database with TeslaMate schema
- Tessie API token

## Setup

1. Clone or download this repository.

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up your environment variables by copying `.env` and filling in your details:
   ```
   TESSIE_API_TOKEN=your_tessie_api_token_here
   DB_HOST=localhost
   DB_PORT=5432
   DB_NAME=teslamate
   DB_USER=teslamate
   DB_PASSWORD=teslamate
   ```

4. Ensure your PostgreSQL database has the TeslaMate schema. You can use the provided `database_example.sql` as a reference.

## Usage

### Option 1: Run locally (requires local Python and database access)

1. Ensure you have Python 3.8+ and access to the TeslaMate PostgreSQL database.

2. Run the script:
```bash
python main.py
```

### Option 2: Run inside TeslaMate Docker container (recommended)

1. Get the database IP address:
```bash
docker inspect teslamate-database-1 | grep -A 5 -B 5 "IPAddress"
```

2. Update the `.env` file with the correct `DB_HOST` (use the IP from step 1).

3. Install Python in the Docker container:
```bash
docker exec teslamate-database-1 apt update && docker exec teslamate-database-1 apt install -y python3 python3-pip python3-venv
```

4. Install Python dependencies in the container:
```bash
docker exec teslamate-database-1 pip3 install --break-system-packages requests python-dotenv psycopg2-binary
```

5. Set the Tessie API token in the container's `.env` file:
```bash
docker exec teslamate-database-1 sed -i 's/TESSIE_API_TOKEN=.*/TESSIE_API_TOKEN=YOUR_REAL_TOKEN_HERE/' /tmp/.env
```

6. Copy the script and config files to the container:
```bash
docker cp YOUR_PATH_TO_REPO/tessie_teslamate_converter/main.py teslamate-database-1:/tmp/

docker cp YOUR_PATH_TO_REPO/tessie_teslamate_converter/.env teslamate-database-1:/tmp/
```

7. Run the script inside the container:
```bash
docker exec -w /tmp teslamate-database-1 python3 main.py
```

The script will:
- Fetch vehicle data from Tessie
- Insert car information into the `cars` table
- Fetch and insert drive sessions into the `drives` table
- Fetch and insert charging sessions into the `charging_processes` table with associated positions
- Fetch additional data (battery health, idles, etc.) and log counts

## Configuration

- Adjust the additional data timeframe by modifying the `timedelta(days=30)` in `main.py`
- For Docker usage, ensure the `.env` file has the correct database IP from `docker inspect`

## Notes

- The script assumes you have access to the Tessie API and a running TeslaMate database.
- Data is inserted in metric units (km, °C) as per TeslaMate's format.
- Some fields may be approximated or left null if not available from the API.
- Historical states are currently skipped due to API format compatibility issues.
- Charges are inserted into `charging_processes` with associated position records.
- Additional data (battery health, idles, etc.) is fetched but not inserted into the database.
- Run the script periodically to keep data up to date.

## TODO

- Fix correct fetching of charges (currently inserts into charging_processes with positions)
- Implement test for data repetition or post-upload cleanup to ensure no duplicated entries

## Troubleshooting

- Ensure your Tessie API token is valid and has the necessary permissions.
- Check database connection settings and IP address for Docker usage.
- Review logs for any errors during data insertion.
- If running in Docker, ensure Python and dependencies are installed in the container.
- Some TeslaMate database versions may have different column names; adjust the script accordingly.