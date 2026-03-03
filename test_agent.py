from google.cloud import discoveryengine_v1beta as discoveryengine
import os

# --- CONFIGURATION ---
# Note: Ensure you have set GOOGLE_APPLICATION_CREDENTIALS 
# or are authenticated via gcloud CLI in your local environment.
PROJECT_ID = "chuy-ai"
LOCATION = "global"
DATA_STORE_ID = "chuy-ai-datastore-1_1772483925028"
ENGINE_ID = DATA_STORE_ID 

def test_agent_query(query_text):
    client = discoveryengine.ConversationalSearchServiceClient()

    # Initialize a new conversation
    conversation_path = client.conversation_path(
        project=PROJECT_ID,
        location=LOCATION,
        data_store=DATA_STORE_ID,
        conversation="-" # '-' creates a new session
    )

    # Prepare the request
    request = discoveryengine.ConverseConversationRequest(
        name=conversation_path,
        query=discoveryengine.TextInput(input=query_text),
        serving_config=client.serving_config_path(
            project=PROJECT_ID,
            location=LOCATION,
            data_store=DATA_STORE_ID,
            serving_config="default_config"
        ),
    )

    print(f"Sending query to Vertex AI: {query_text}...")
    
    try:
        response = client.converse_conversation(request)
        print("\n--- RESPONSE ---")
        print(f"Answer: {response.reply.reply}")
        print("-" * 30)
        if response.reply.references:
            print("Sources used:")
            for ref in response.reply.references:
                print(f"- {ref.uri}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    query = input("Enter your question for Chuy AI: ")
    test_agent_query(query)
