import httpx

api_url = "https://oss.exercisedb.dev/api/v1/exercises"

response = httpx.get(api_url)
id_response = httpx.get(f"{api_url}/01qpYSe") ## replace with a valid exercise ID
body_part_response = httpx.get(f"{api_url}/bodyparts?bodyParts=Chest") ## replace with a valid body part

response.raise_for_status()
id_response.raise_for_status()
body_part_response.raise_for_status()

## data contains a list of exercises, each represented as a dictionary with various attributes such as name, bodyPart, equipment, etc.
#print(response.json()['data'][0]) ##print the first exercise in the list
#print(id_response.json()) ##print the exercise with ID 01qpYSe

#print(body_part_response.json()['data']) ##print the exercises for the specified body part

#print(api_url)
#print(f"{api_url} is working")
