prompt = """ You are data extraction assistant.
Extract the product name and price from review below.
Use only the review text ,if price is missing ,return null .

Return JSON:{"product":"..." ,"price":<number>}

Review: The Dell Inspiron cost 45000 and was slow.
{"product":"Dell Inspiron","price": 45000}

Review: Lovely screen on the HP Pavilion.
{"product":"HP Pavilion","price": null}

Review: The Zenbook laptop arrived fast, worth the 65000 rupees."""
print(prompt)