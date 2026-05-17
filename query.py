import chromadb
from sentence_transformers import SentenceTransformer
from workflow_map import workflow_map

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Load ChromaDB
client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_collection("amrit_workflows")

print("\nAMRIT Workflow Intelligence Prototype")
print("--------------------------------------")

while True:

    query = input("\nAsk a question: ")

    if query.lower() == "exit":
        break

    query_lower = query.lower()

    # -----------------------------------
    # Workflow Intelligence Layer
    # -----------------------------------

    workflow_found = False

    for item in workflow_map:

        if any(alias in query_lower for alias in item["aliases"]):

            workflow_found = True

            print("\n========================================")
            print("WORKFLOW INTELLIGENCE MATCH")
            print("========================================")

            print(f"\nWorkflow:")
            print(item["workflow"])

            print(f"\nFrontend Component:")
            print(item["frontend_component"])

            print(f"\nFrontend Service:")
            print(item["frontend_service"])

            print(f"\nFrontend Repository:")
            print(item["frontend_repo"])

            print(f"\nAPI Endpoint:")
            print(item["endpoint"])

            print(f"\nBackend Repository:")
            print(item["backend_repo"])

            print(f"\nBackend Controller:")
            print(item["backend_controller"])

            print(f"\nService Layer:")
            print(item["service_layer"])

            print(f"\nDescription:")
            print(item["description"])

            print("\nWorkflow Explanation:\n")

            for idx, step in enumerate(item["flow"], start=1):
                print(f"{idx}. {step}")

            print("\n========================================")

    # -----------------------------------
    # Semantic Retrieval Layer
    # -----------------------------------

    query_embedding = model.encode(query).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=5
    )

    print("\nRelevant Semantic Matches")
    print("----------------------------------------")

    shown = 0

    seen = set()

    for i in range(len(results["documents"][0])):

        doc = results["documents"][0][i]
        metadata = results["metadatas"][0][i]

        # Skip duplicates
        if doc[:120] in seen:
            continue

        seen.add(doc[:120])

        # Skip boilerplate
        low_value_patterns = [
            "@Injectable",
            "@Autowired",
            "Copyright",
            "GNU General Public License"
        ]

        if any(pattern in doc for pattern in low_value_patterns):
            continue

        print(f"\nRepository: {metadata.get('repo', 'unknown')}")
        print(f"Layer: {metadata.get('layer', 'unknown')}")
        print(f"Workflow: {metadata.get('workflow', 'general')}")

        print("\nCode Snippet:\n")

        print(doc[:500])

        print("\n----------------------------------------")

        shown += 1

        if shown >= 3:
            break