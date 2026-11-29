import streamlit as st
from transformers import pipeline, logging

logging.set_verbosity_error()


def summarization_func(text_input,pipeline_instance):
    
    if not text_input or not text_input.strip():
        return ""
    
    token=len(pipeline_instance.tokenizer.encode(
        text_input,
        add_special_character=False
        
    ))
    
    max_token=token.max(1,(text_input * 0.5))

    output = pipeline_instance(
        text_input,
        max_new_tokens=max_token,
        do_sample=True,
        num_beams=5,
        length_penalty=0.7,
        repetition_penalty=1.2,
    )

    return output[0]["summary_text"]


if __name__ == "__main__":
    text_input = "any input"
    obj = summarization_func(text_input)
    print(obj)