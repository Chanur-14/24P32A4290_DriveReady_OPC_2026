
import chromadb

client = chromadb.PersistentClient(path="data/chroma")

collection = client.get_or_create_collection(
    name="travel_faqs"
)

faqs = [
    "Passengers should carry a valid government-issued photo ID while travelling.",
    "Bus passengers should confirm their boarding point and reporting time before departure.",
    "Train passengers should check their PNR status and carry valid identification.",
    "Air passengers should check airline baggage limits and arrive early for security checks.",
    "Passengers should check cancellation and refund rules with their transport operator.",
    "Passengers should keep their ticket or booking confirmation available during travel."
]

if collection.count() == 0:
    collection.add(
        documents=faqs,
        ids=[f"faq_{i}" for i in range(len(faqs))]
    )


def search_faq(question: str) -> str:
    results = collection.query(
        query_texts=[question],
        n_results=1
    )

    if not results["documents"] or not results["documents"][0]:
        return "Sorry, I could not find relevant travel information."

    return results["documents"][0][0]
