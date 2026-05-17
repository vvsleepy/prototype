import os
import chromadb
from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Create ChromaDB client
client = chromadb.PersistentClient(path="./chroma_db")

# Create collection
collection = client.get_or_create_collection("amrit_workflows")

DATA_FOLDER = "data"

documents = []
metadatas = []
ids = []

for filename in os.listdir(DATA_FOLDER):

    filepath = os.path.join(DATA_FOLDER, filename)

    with open(filepath, "r", encoding="utf-8") as file:
        content = file.read()

    chunks = content.split("\n\n")

    for idx, chunk in enumerate(chunks):

        if len(chunk.strip()) < 40:
            continue

        metadata = {
            "source": filename,
            "repo": "unknown",
            "layer": "unknown",
            "workflow": "general",
            "related_repo": "none"
        }

        # -----------------------------------
        # Frontend Component Layer
        # -----------------------------------

        if filename == "appointment-view.component.ts":

            metadata["repo"] = "Scheduler-UI"
            metadata["layer"] = "frontend-component"
            metadata["related_repo"] = "Scheduler-API"

            if "getAllAppointment" in chunk:
                metadata["workflow"] = "appointment retrieval"

            elif "cancelTCRequest" in chunk:
                metadata["workflow"] = "appointment cancellation"

            elif "getSpecialist" in chunk:
                metadata["workflow"] = "specialist retrieval"

        # -----------------------------------
        # Frontend Service Layer
        # -----------------------------------

        elif filename == "scheduler.service.ts":

            metadata["repo"] = "Scheduler-UI"
            metadata["layer"] = "frontend-service"
            metadata["related_repo"] = "Scheduler-API"

            if "getAllAppointments" in chunk:
                metadata["workflow"] = "appointment retrieval"

            elif "markAvailability" in chunk:
                metadata["workflow"] = "specialist availability"

            elif "cancelBeneficiaryTCRequest" in chunk:
                metadata["workflow"] = "appointment cancellation"

            elif "getAllEvents" in chunk:
                metadata["workflow"] = "calendar events"

        # -----------------------------------
        # Backend Controller Layer
        # -----------------------------------

        elif filename == "SchedulingController.java":

            metadata["repo"] = "Scheduler-API"
            metadata["layer"] = "backend-controller"
            metadata["related_repo"] = "Scheduler-UI"

            if "bookSlot" in chunk:
                metadata["workflow"] = "slot booking"

            elif "cancelBookedSlot" in chunk:
                metadata["workflow"] = "appointment cancellation"

            elif "markavailability" in chunk:
                metadata["workflow"] = "specialist availability"

            elif "getdayview" in chunk:
                metadata["workflow"] = "appointment retrieval"

            elif "monthview" in chunk:
                metadata["workflow"] = "calendar events"

        documents.append(chunk)
        metadatas.append(metadata)
        ids.append(f"{filename}_{idx}")

# Generate embeddings
print("Generating embeddings...")

embeddings = model.encode(documents).tolist()

# Store in ChromaDB
collection.add(
    documents=documents,
    embeddings=embeddings,
    metadatas=metadatas,
    ids=ids
)

print("\n✅ Ingestion complete!")
print(f"Indexed {len(documents)} chunks.")