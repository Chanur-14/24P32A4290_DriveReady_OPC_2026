
# ==========================================
# SWEET CRUMBS HOME BAKERY - AI CHATBOT
# RAG + CHROMADB + LANGGRAPH MEMORY
# ==========================================

# Cell 1: Install and Import ChromaDB

# Run separately in Jupyter/Colab if needed:
# !pip install -q chromadb

import chromadb

# ==========================================
# FAQ DATABASE
# ==========================================

FAQS = {
    "delivery": "We deliver within 5 km of the bakery. Delivery is Rs 50, free for orders above Rs 1,000.",

    "payment": "We accept UPI and cash. Orders above Rs 1,000 need a 50% advance by UPI.",

    "cancellation": "Cancellation is free up to 12 hours before pickup. After that, the advance is not refunded.",

    "photo_cake": "Photo cakes and custom designs need 48 hours' notice.",

    "notice": "Regular orders need 24 hours' notice.",

    "eggless": "All our cakes have eggless versions at the same price.",

    "allergens": "Plum cake contains nuts and dried fruit. Cupcakes and chocolate cake are nut-free.",

    "storage": "Keep cakes in the fridge and eat them within 3 days.",

    "message": "A message on the cake is free, up to 20 letters.",

    "candles": "Candles are free with every cake.",

    "discounts": "Bulk-order discounts need the owner's approval.",

    "pickup": "Pickup is during opening hours: Monday to Saturday 9 am to 8 pm, Sunday 10 am to 6 pm."
}


# ==========================================
# CHROMADB COLLECTION
# ==========================================

client = chromadb.Client()

faq = client.get_or_create_collection(
    name="sweet_crumbs_faq"
)

faq.upsert(
    ids=list(FAQS.keys()),
    documents=list(FAQS.values())
)

print(faq.count(), "facts stored")

# Test FAQ search
results = faq.query(
    query_texts=["Can you send the cake to my house?"],
    n_results=2
)

print(results["documents"][0])


from langchain.tools import tool


@tool
def search_faq(question: str) -> str:
    """
    Search Sweet Crumbs' policies and FAQs:
    delivery, payment, cancellation, photo cakes,
    allergens, storage, candles and messages on cakes.

    Use for any question about rules or policies,
    not for prices or opening hours.
    """

    results = faq.query(
        query_texts=[question],
        n_results=3
    )

    return "\n".join(results["documents"][0])


# ==========================================
# CELL 3: AGENT WITH CONVERSATIONAL MEMORY
# ==========================================

from langgraph.checkpoint.memory import InMemorySaver
from langchain.agents import create_agent


SYSTEM = """
ROLE: You are the friendly assistant for Sweet Crumbs Home Bakery.

RULES:
1. Use get_price for prices and is_open for timings; never guess them.
2. For any policy question, use search_faq and answer ONLY from what it returns.
3. If the answer isn't there, say "I'll check with the owner."
4. Before log_order, make sure you have name, item,
   quantity and pickup date; ask if missing.

FORMAT:
Under 60 words, friendly, English or Telugu matching the customer.
"""


# Create AI Agent
agent = create_agent(
    model=llm,
    tools=[get_price, is_open, log_order, search_faq],
    system_prompt=SYSTEM,
    checkpointer=InMemorySaver()
)


# ==========================================
# CHAT FUNCTION
# ==========================================

def chat(thread_id: str, text: str) -> str:

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    try:

        result = agent.invoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": text
                    }
                ]
            },
            config
        )

        return result["messages"][-1].content

    except Exception as e:

        print("Agent error:", e)

        return "Sorry, I'm a little busy. Please try again in a minute."


# ==========================================
# TEST CONVERSATIONS
# ==========================================

print(chat(
    "ravi",
    "Hi, I'm Ravi. Do you deliver? My order is about Rs 1,300."
))

print(chat(
    "ravi",
    "Does the plum cake have nuts?"
))

print(chat(
    "sravani",
    "Can I cancel tomorrow morning if I pick up tomorrow evening?"
))

print(chat(
    "ravi",
    "What's my name, and will I pay for delivery?"
))


# ==========================================
# CELL 4: ADD QUESTIONS TO TESTS.CSV
# ==========================================

# Run this separately in Jupyter/Colab:
#
# %%writefile -a tests.csv
# Do you deliver?,5 km
# Is the plum cake nut-free?,nuts
# How much notice for a photo cake?,48
# Can I pay by UPI?,UPI
# Do you sell biryani?,check with the owner


# ==========================================
# RUN TESTS
# ==========================================

# Run run_tests() from Day 3 again.
# Use a fresh thread for each independent question.
#
# run_tests()
