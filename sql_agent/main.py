import sys
import os
import argparse

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from sql_agent.agent.agent import Agent

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--api-key", required=True, help="Google AI API key")
    parser.add_argument("--db-name", default="sql_agent.db", help="Database name")
    parser.add_argument("--csv-path", help="Path to the CSV file to load")
    parser.add_argument("--query", help="Query to execute")
    args = parser.parse_args()

    agent = Agent(api_key=args.api_key, db_name=args.db_name)

    if args.csv_path:
        agent.db.load_csv(args.csv_path)

    if args.query:
        result = agent.execute(args.query)
        print(result)
    else:
        while True:
            query = input("Enter your query: ")
            if query == "exit":
                break
            result = agent.execute(query)
            print(result)

if __name__ == "__main__":
    main()
