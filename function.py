def format_with_spec(value,spec):
    """Return format(value,spec)as a string."""
    return format(value,spec)

# Taking the input value
value = 145
spec = 'o'   # 'o' is the format code for octal (base-8)

result = format_with_spec(value, spec)
print("format_with_spec(145, 'o') ->", result)
print("type(result) ->", type(result))

# f-string equivalent
print("f-string equivalent:", f"{value:{spec}}")

# Alternate form with prefix (0o)
print("With '#' flag (alternate form):", format(value, '#o'))


# Manual conversion to octal (for clarity)
n = value
remainders = []
while n > 0:
    remainders.append(n % 8)
    n //= 8
manual_octal = ''.join(str(d) for d in reversed(remainders)) or '0'
print("Manual octal (from remainders):", manual_octal)

# Verify numeric equivalence
print("int(result, 8) ->", int(result, 8))