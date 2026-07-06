# LangChain Output Parsers Tutorial

This tutorial explains every file in the `langchain-output-parsers` folder. It covers what each script does, how it works, and the key Python syntax used.

## Folder Overview

Files in `langchain-output-parsers`:
- `.env`
- `.gitignore`
- `jsonoutputparser.py`
- `pydanticoutputparser.py`
- `stroutputparser.py`
- `stroutputparser1.py`
- `structuredoutputparser.py`

This folder demonstrates how to use LangChain with output parsers, including simple string parsing, JSON parsing, Pydantic model parsing, and structured response parsing.

---

## `.env`

Purpose:
- Stores local environment variables that should not be committed to version control.
- Provides placeholders for secrets such as API tokens.

Contents:
```env
# Local environment variables for the LangChain output parser examples

HUGGINGFACEHUB_API_TOKEN=your_huggingfacehub_api_token_here
HF_TOKEN=your_huggingfacehub_api_token_here
```

Explanation:
- `HUGGINGFACEHUB_API_TOKEN` and `HF_TOKEN` are placeholder variables used by Hugging Face clients.
- These values are loaded by `python-dotenv` in the Python scripts.
- Do not commit real API tokens to Git.

---

## `.gitignore`

Purpose:
- Tells Git which files and folders should be ignored.
- Prevents local environment files and virtual environments from being committed.

Contents:
```gitignore
.env
venv/
.venv/
__pycache__/
*.pyc
```

Explanation:
- `.env` is ignored because it contains local secrets.
- `venv/` and `.venv/` are ignored because they contain installed packages and binary files.
- `__pycache__/` and `*.pyc` are ignored because they are compiled Python bytecode.

---

## `stroutputparser.py`

Purpose:
- Demonstrates calling a Hugging Face model using `ChatHuggingFace`.
- Builds two prompt templates and runs them sequentially.
- Does not use a structured parser object in the first script.

Code walk-through:

```python
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()
```
- `from ... import ...` is an import statement.
- `load_dotenv()` reads the `.env` file and sets environment variables.

```python
llm = HuggingFaceEndpoint(
    repo_id="google/gemma-2-2b-it",
    task="text-generation"
)
```
- Creates a `HuggingFaceEndpoint` object.
- `repo_id` selects the Hugging Face model repository.
- `task="text-generation"` tells the model to generate text.

```python
model = ChatHuggingFace(llm=llm)
```
- Wraps the endpoint in a chat-style interface.

```python
template1 = PromptTemplate(
    template='Write a detailed report on {topic}',
    input_variables=['topic']
)
```
- `PromptTemplate` defines a template with a placeholder variable.
- `input_variables` lists variables that will be replaced later.

```python
prompt1 = template1.invoke({'topic':'black hole'})
```
- `invoke()` fills the template with actual values.

```python
result = model.invoke(prompt1)
```
- Sends the filled prompt to the model.
- `result.content` contains the text output.

```python
prompt2 = template2.invoke({'text':result.content})
result1 = model.invoke(prompt2)
print(result1.content)
```
- Builds and sends a second prompt that summarizes the first prompt result.
- Prints the summary text.

Syntax notes:
- Function calls use parentheses: `function(arg1, arg2)`.
- Keyword arguments use `name=value`.
- Strings may be quoted with single quotes `'...'` or double quotes `"..."`.
- Comments begin with `#` and are ignored by Python.

---

## `stroutputparser1.py`

Purpose:
- Demonstrates a pipeline with a string-based output parser.
- Uses `ChatOpenAI` instead of a Hugging Face chat model.
- Connects a prompt template, model, and parser in a chained form.

Code walk-through:

```python
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
```
- Loads environment variables and imports required classes.

```python
model = ChatOpenAI()
```
- Creates an OpenAI chat model object.
- This requires API credentials to be present in environment variables.

```python
parser = StrOutputParser()
```
- Creates a parser that expects string output.

```python
chain = template1 | model | parser | template2 | model | parser
```
- Builds a pipeline using the pipe operator (`|`).
- Each stage passes its output to the next stage.
- This is a functional-style way to build a LangChain pipeline.

```python
result = chain.invoke({'topic':'black hole'})
print(result)
```
- Runs the entire chain with a topic input.

Syntax notes:
- The pipe operator (`|`) is used to connect pipeline components.
- This operator is overloaded by LangChain classes to represent sequential composition.

---

## `jsonoutputparser.py`

Purpose:
- Demonstrates how to ask the model for JSON-formatted output.
- Uses `JsonOutputParser` to extract structured JSON data.

Code walk-through:

```python
parser = JsonOutputParser()
```
- Creates a parser that expects JSON output.

```python
template = PromptTemplate(
    template='Give me 5 facts about {topic} \n {format_instruction}',
    input_variables=['topic'],
    partial_variables={'format_instruction': parser.get_format_instructions()}
)
```
- `partial_variables` injects parser instructions into the prompt.
- `parser.get_format_instructions()` returns text explaining how the model should format JSON.

```python
chain = template | model | parser
```
- Chains the prompt, model, and parser.
- The parser validates and parses the model output.

```python
result = chain.invoke({'topic':'black hole'})
print(result)
```
- Prints the parsed JSON result or the structured object returned by the parser.

Syntax notes:
- `
` inside a string is a newline escape sequence.
- `partial_variables` is a dictionary mapping variable names to values.

---

## `pydanticoutputparser.py`

Purpose:
- Demonstrates using `PydanticOutputParser` to parse model output into a typed Pydantic model.
- Shows how to define a model schema using `pydantic.BaseModel`.

Code walk-through:

```python
from pydantic import BaseModel, Field
```
- Imports Pydantic classes that define data models.

```python
class Person(BaseModel):
    name: str = Field(description='Name of the person')
    age: int = Field(gt=18, description='Age of the person')
    city: str = Field(description='Name of the city the person belongs to')
```
- Defines a `Person` class with typed fields.
- `name: str` means the field must contain a string.
- `age: int = Field(gt=18, ...)` specifies a validation rule: age must be greater than 18.

```python
parser = PydanticOutputParser(pydantic_object=Person)
```
- Creates a parser tied to the `Person` model.

```python
template = PromptTemplate(
    template='Generate the name, age and city of a fictional {place} person \n {format_instruction}',
    input_variables=['place'],
    partial_variables={'format_instruction': parser.get_format_instructions()}
)
```
- Provides the model with instructions on how to format output to match the `Person` schema.

```python
final_result = chain.invoke({'place':'sri lankan'})
print(final_result)
```
- Prints a `Person` object or parsed structure.

Syntax notes:
- `class Person(BaseModel):` declares a class that extends `BaseModel`.
- `Field(description='...')` gives metadata and validation rules.

---

## `structuredoutputparser.py`

Purpose:
- Demonstrates `StructuredOutputParser` with a response schema list.
- Uses a schema-based format to request specific named fields.

Code walk-through:

```python
from langchain.output_parsers import StructuredOutputParser, ResponseSchema
```
- Imports the structured output parser and schema helper.

```python
schema = [
    ResponseSchema(name='fact_1', description='Fact 1 about the topic'),
    ResponseSchema(name='fact_2', description='Fact 2 about the topic'),
    ResponseSchema(name='fact_3', description='Fact 3 about the topic'),
]
```
- Defines a list of expected response fields.
- Each schema entry includes a name and a description.

```python
parser = StructuredOutputParser.from_response_schemas(schema)
```
- Builds a parser from the schema.

```python
template = PromptTemplate(
    template='Give 3 fact about {topic} \n {format_instruction}',
    input_variables=['topic'],
    partial_variables={'format_instruction':parser.get_format_instructions()}
)
```
- Adds parser-format instructions to the prompt.

```python
chain = template | model | parser
result = chain.invoke({'topic':'black hole'})
print(result)
```
- Runs the chain and prints the parsed structured output.

Syntax notes:
- `ResponseSchema(name='fact_1', description='...')` is a constructor call.
- `from_response_schemas` is a class method that returns a parser instance.

---

## How the Folder Works Together

1. `.env` contains secrets and is loaded at runtime by each script.
2. `.gitignore` prevents local files from being committed.
3. Each Python script creates a prompt template, chooses a model, and optionally uses a parser.
4. The scripts show increasing levels of structure:
   - `stroutputparser.py` uses plain text output.
   - `stroutputparser1.py` uses a string parser in a pipeline.
   - `jsonoutputparser.py` uses a JSON parser.
   - `pydanticoutputparser.py` uses a typed Pydantic model parser.
   - `structuredoutputparser.py` uses a schema-based structured parser.

---

## Running the Examples

1. Install dependencies in the current folder environment.
2. Add real tokens to `.env` if needed.
3. Run the scripts:
   - `python stroutputparser.py`
   - `python stroutputparser1.py`
   - `python jsonoutputparser.py`
   - `python pydanticoutputparser.py`
   - `python structuredoutputparser.py`

---

## Python Syntax Summary

- `import module` imports a module.
- `from module import Name` imports a specific class or function.
- `class Name(BaseClass):` defines a class.
- `function(arg1, arg2=default)` calls a function with positional and keyword arguments.
- `variable = value` assigns a value.
- `# comment` adds a comment.
- `[]` defines a list.
- `{}` defines a dictionary.
- `()` defines a tuple or groups expressions.
- `|` is used by LangChain to chain pipeline components.

---

## Notes

- The folder demonstrates both Hugging Face and OpenAI model integration.
- The parser instructions are critical when asking the model to return structured output.
- `load_dotenv()` must run before any code that depends on environment variables.
