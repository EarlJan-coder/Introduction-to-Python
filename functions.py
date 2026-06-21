# function is a container to make code clean and manageable
# Parameter = Placeholder, Argument = value given to the paramater :)
# keyword argument = function(paramater = "Argument") note: use Keyword Argument after the Positional Argument

def greet_user(first_name, last_name):
    print(f"Hi There, {first_name} {last_name}!")
    print("Welcome Aboard")
    

print("Start")
greet_user("Earl", "Malatag")
print("Finish")