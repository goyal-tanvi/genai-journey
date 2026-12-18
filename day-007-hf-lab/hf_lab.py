from huggingface_hub  import list_models, model_info

for m in list_models(search="llama",limit=3):
    print(m.id)

info =model_info("llamaindex/OCRia-nano")    
print(info.id , info.downloads, info.tags[:5])
print([t for t in info.tags if t.startswith("license:")])

    