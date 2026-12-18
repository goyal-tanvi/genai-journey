Open weight model live on HUb , and licence decides what you may do with them .

for HF lab 
print([t for t in info.tags if t.startswith("license:")]) 

if this will print license:others , means it is not a standard license  it is having custom license.

Lab summary :

list_models(search=..., limit=...) lists Hub models
model_info(id) returns downloads, tags, etc.
License is a tag: [t for t in info.tags if t.startswith("license:")]
license:other = custom terms, read the model page before commercial use


Prompting : zero shot , few shot , role based:

Zero-shot = instruction only
Few-shot = instruction + 2-5 worked examples
Examples set format and edge(neg case ex: price can be null not every time numbers) cases
Role changes tone/perspective, not facts
Examples cost tokens on every call


