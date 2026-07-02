Each folder has one responsibility.

Folder -	Purpose
app -	Starts FastAPI
models -	Deal, Contact, Account classes
services -	Business logic
mock_data -	Fake CRM data
connectors- 	CRM Interface
adapters -	Salesforce/HubSpot implementation
tests -	  Unit tests
docs -	 Architecture docs


app = FastAPI() - Creates our server.

Swagger? This is where we'll test our APIs.
Swagger UI - http://127.0.0.1:8000/docs

