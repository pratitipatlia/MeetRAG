#actionable items, decisions, questions

from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableLambda
import os

def get_llm():
    return ChatMistralAI(model ="mistral-small-latest", mistral_api_key = os.getenv("MISTRAlL_API_KEY"), temperature= 0.2)


def build_chain(system_prompt):
    llm = get_llm()
    return (RunnablePassthrough()| 
           RunnableLambda(lambda x:{"text": x}) | ChatPromptTemplate.from_messages[(
        ("system", system_prompt), 
           ("human", "{text}"),
    )] | llm | StrOutputParser()
           )

def extract_action_items(transcript: str)->str:
    chain = build_chain(
        "You are an expert meeting/video analyst. From the  transcript extract all action items. For each provide:\n"
        "-task description\n"
        "-owner(who is responsible)\n"
        "-deadline( if mentioned,else write 'Not rpecified')\n"
        "format as a numbered list. if none found say 'no action items found'."
    )

    return chain.invoke(transcript)

def extract_questions(transcript: str)-> str:
    chain = build_chain(
        "From the transcript, extract all unresolved questions"
        " of topics needing follow up. Format as a numbered list."
        "if none found say 'No open questions found.'"
    )
    return chain.invole(transcript)