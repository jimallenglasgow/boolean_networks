##source standard_venv_3_14/bin/activate

#to run: python3 input_output.py

########################################################

##libraries

import random
from random import randint
import numpy as np
import csv

import pandas as pd

###############################################################

number_of_inputs=np.random.randint(4)+1

print("number_of_inputs = ", number_of_inputs)

no_poss_rules=2**number_of_inputs

sel_node_rule_id=np.random.randint(2**no_poss_rules)

print("sel_node_rule_id = ", sel_node_rule_id)

sel_node_rule=np.binary_repr(sel_node_rule_id, width=no_poss_rules)

print("sel_node_rule")

print(sel_node_rule)

##display the possible inputs and the rule

no_poss_inputs=2**number_of_inputs

all_possible_inputs=np.zeros([no_poss_inputs, number_of_inputs+2])

for i in np.arange(no_poss_inputs):

    sel_input=np.binary_repr(i, width=number_of_inputs)
    
    for j in np.arange(number_of_inputs):
    
        all_possible_inputs[i, j]=sel_input[j]
        
all_possible_inputs[:, number_of_inputs]=np.arange(no_poss_inputs)

for i in np.arange(no_poss_inputs):

    all_possible_inputs[i, number_of_inputs+1]=sel_node_rule[i]

print("all_possible_inputs and rule")

print(all_possible_inputs)

#################

input_values=np.random.randint(2, size=number_of_inputs)

print("input_values = ", input_values)

def Calc_Output(input_values, sel_node_rule_id):

    no_input_values=len(input_values)
    
    number_poss_inputs=2**no_input_values

    ##calculate the output

    selected_output_id=np.sum(input_values*2**np.arange(len(input_values)-1, -1, -1))

    print("selected_output_id = ", selected_output_id)

    #no_poss_rules=2**number_poss_inputs

    sel_node_rule=np.binary_repr(sel_node_rule_id, width=number_poss_inputs)
    
    print("sel_node_rule = ", sel_node_rule)

    sel_output=sel_node_rule[selected_output_id]
    
    return(sel_output)

sel_output=Calc_Output(input_values, sel_node_rule_id)

print("output = ", sel_output)











