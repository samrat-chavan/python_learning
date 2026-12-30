# The @property decorator is a built-in Python feature that lets you access a method like a regular attribute 
# without parentheses ()

# It is the standard way to implement getters, setters, and deleters in Python, 
# allowing you to add validation or calculation logic behind the scenes while keeping clean dot-notation syntax

"""
• Getter (@property). Defines what happens when you read the attribute (obj.attr). 
    If you only define this, the attribute becomes read-only.
• Setter (@<name>.setter). Defines what happens when you assign a value to the attribute (obj.attr = value), 
    typically used for validation.
• Deleter (@<name>.deleter). Defines what happens when you delete the attribute (del obj.attr).
"""

class Circle:
    def __init__(self, radius):
        self.radius = radius  # Triggers the setter below

    @property
    def radius(self):
        """Getter: returns the internal _radius."""
        return self._radius

    @radius.setter
    def radius(self, value):
        """Setter: validates the value before storing it."""
        if value <= 0:
            raise ValueError("Radius must be positive.")
        self._radius = value

    @property
    def area(self):
        """Read-only computed property."""
        return 3.14159 * (self._radius ** 2)

# Usage looks like standard attribute access:
c = Circle(5)
print(c.radius)  # Output: 5 (calls getter)
print(c.area)    # Output: 78.53975 (computed dynamically)

c.radius = 10    # Valid (calls setter)
# c.radius = -2  # Raises ValueError: Radius must be positive.
# c.area = 50    # Raises AttributeError (no setter defined)

print(c.area)    # Output: 314.159