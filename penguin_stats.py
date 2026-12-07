
# Function to calculate penguin species percentages
def calculate_percentage(count, total):
  """This function is used to calculate the penguin species percentages."""
  return count / total * 100

# Function to calculate penguin species size
def classify_species(percent):
  """This function is used to calculate the penguin species size."""
  if percent < 25:
    return "small"
  elif (percent >= 25) and (percent < 40):
    return "medium"
  else:
    return "large"

# Function to get relative size (smallest, middle-sized, largest)
def get_position_description(
    selected_species,
    largest_species,
    smallest_species
):
  """This function determines species relative size position among groups."""
  if selected_species == largest_species:
    return "largest"
  elif selected_species == smallest_species:
    return "smallest"
  else:
    return "middle-sized"
