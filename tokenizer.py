import tiktoken

user_input = input("Hi, What is your query? ")

tiktoken_enc = tiktoken.encoding_for_model('gpt-4o')
user_encoded_input = tiktoken_enc.encode(user_input)

print(f"Tokenization for '{user_input}' is {user_encoded_input}")