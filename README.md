# Tiktoken MCP Server

This is a Model Context Protocol (MCP) server for the `tiktoken` library. It exposes `tiktoken`'s encoding and decoding functionality as tools that can be used by AI assistants.

## Installation

1. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

To run the server, execute the following command:

```bash
python main.py
```

The server will start and be available for MCP clients to connect to.

## Tools

### `encode`

Encodes a string into a list of tokens.

- **Inputs:**
  - `text` (str): The string to encode.
  - `encoding_name` (str, optional): The name of the encoding to use. Defaults to `"cl100k_base"`.
- **Output:**
  - `list[int]`: A list of tokens.

### `decode`

Decodes a list of tokens into a string.

- **Inputs:**
  - `tokens` (list[int]): The list of tokens to decode.
  - `encoding_name` (str, optional): The name of the encoding to use. Defaults to `"cl100k_base"`.
- **Output:**
  - `str`: The decoded string.
