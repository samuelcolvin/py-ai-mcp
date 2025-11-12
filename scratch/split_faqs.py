#!/usr/bin/env python3
"""Temporary script to split faqs.txt into sections and create faqs.py"""

# Read the FAQ file
with open('faqs.txt', 'r') as f:
    content = f.read()

# Split by the separator
sections = content.split('\n---\n')

# Clean up sections (strip whitespace)
sections = [section.strip() for section in sections if section.strip()]

# Write to faqs.py
with open('faqs.py', 'w') as f:
    f.write('"""FAQ sections for Py AI event series"""\n\n')
    f.write('faqs: list[str] = [\n')

    for i, section in enumerate(sections):
        # Escape backslashes and quotes for Python string literal
        escaped = section.replace('\\', '\\\\').replace('"""', r'\"""')

        f.write('    """')
        f.write(escaped)
        f.write('"""')

        if i < len(sections) - 1:
            f.write(',\n')
        else:
            f.write('\n')

    f.write(']\n')

print(f"Successfully created faqs.py with {len(sections)} sections")
