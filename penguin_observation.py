
from penguin import Penguin

class PenguinObservation(Penguin):
  def __init__(self, sample_number, species, \
               body_mass, bill_length, bill_depth):
    # Call base class constructor w/ sample_number, species, body_mass
    Penguin.__init__(self, sample_number, species, body_mass)

    # Initialize additional instance attributes bill length and bill depth
    self.bill_length = bill_length
    self.bill_depth = bill_depth
  
  def display_info(self):
    # Call the base class display_info
    Penguin.display_info(self)

    # Override and display the additional bill length and bill depth attributes
    print(f"Bill length: {self.bill_length:.1f} mm")
    print(f"Bill depth: {self.bill_depth:.1f} mm")
