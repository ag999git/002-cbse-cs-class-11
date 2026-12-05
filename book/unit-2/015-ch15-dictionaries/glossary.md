# Chapter 15: glossary

Every word explained in the chapter, in alphabetical order, with the section of the book where it is explained.

- **Default**: the value `get()` or `pop()` gives back when the key is not there: `prices.get("Hat", 0)` gives 0 (15.3).
- **Dictionary**: a collection of key-value pairs in curly brackets, in which each key leads straight to its value: `{"Cap": 299}` (15.1).
- **Empty dictionary**: a dictionary with no items, `{}` or `dict()` (15.2).
- **Frequency**: how many times a value appears (15.9).
- **Hashable**: a value from which a dictionary can work out where to keep a pair; only such values can be keys: strings, numbers, tuples of them (15.2).
- **Item**: one key-value pair of a dictionary, such as `"Cap": 299` (15.1).
- **Key**: the name by which a value is found in a dictionary; unique and immutable (15.1).
- **Lookup**: going from a key straight to its value, without searching (15.1).
- **Lookup table**: a dictionary holding one kind of fact about many things, such as the price of each item (15.1).
- **Mapping**: a collection that maps each key to one value, one way only (15.1).
- **Mode**: the value that appears most often (15.9).
- **Record**: a group of related values about one thing, kept as one value, such as (name, marks) (15.8).
- **Shallow copy**: a new dictionary with the same keys and values; a list kept as a value is shared, not copied (15.7).
- **Traverse**: go through every item of a collection, one at a time, with a loop (15.5).
- **Unhashable**: cannot be a key; a list is unhashable, so `{[1, 2]: "x"}` gives `TypeError: unhashable type: 'list'` (15.2).
- **Value**: what is kept under a key; any type (15.1).
- **View**: what `keys()`, `values()` and `items()` give: a live look at the dictionary, not a separate list (15.5).
