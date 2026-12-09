##source standard_venv_3_14/bin/activate

#to run: python3 boolean_networks.py

########################################################

##libraries

import random
from random import randint
import numpy as np
import csv

import matplotlib as mpl
import matplotlib.pyplot as plt

import seaborn as sns

import pandas as pd

##figure plotting option

plt.rcParams['figure.figsize'] = [20, 12] ##size

##############################################################

##function to calculate the output

def Calc_Output(input_values, sel_node_rule_id):

    no_input_values=len(input_values)
    
    number_poss_inputs=2**no_input_values

    ##calculate the output

    selected_output_id=np.sum(input_values*2**np.arange(len(input_values)-1, -1, -1))

#    print("selected_output_id = ", selected_output_id)

    #no_poss_rules=2**number_poss_inputs

    sel_node_rule=np.binary_repr(sel_node_rule_id, width=number_poss_inputs)
    
 #   print("sel_node_rule = ", sel_node_rule)

    sel_output=sel_node_rule[int(selected_output_id)]
    
    return(sel_output)

###############################################################

##variables

N=20 ##number of nodes

no_time_steps=100

number_of_initial_conditions=16

#node_connections=np.identity(N)

node_connections=np.zeros([N, N])

for sel_node in np.arange(N):

    all_poss_nodes_to_select_from=np.arange(N)
    
    sel_nodes_to_select_from=np.random.permutation(np.delete(all_poss_nodes_to_select_from, sel_node))
    
    print(sel_nodes_to_select_from)
    
    no_input_nodes=3#int(np.random.randint(4)+1)
    
    sel_input_nodes=sel_nodes_to_select_from[0:no_input_nodes]
    
    node_connections[sel_input_nodes, sel_node]=1
    
print("node_connections")

print(node_connections)

##number of node inputs

number_node_inputs=np.sum(node_connections, axis=0)

print("number_node_inputs")

print(number_node_inputs)

##calculate the number of possible rules

number_of_possible_rules=2**(number_node_inputs)

print("number_of_possible_rules")

print(number_of_possible_rules)

##select the node rules

node_rules=np.zeros(N)

for i in np.arange(N):

    node_rules[i]=np.random.randint(2**number_of_possible_rules[i])

print("node_rules")

print(node_rules)

###########################################

##initialise node values

no_plot_rows=int(np.ceil(np.sqrt(number_of_initial_conditions)))

no_plot_cols=int(np.ceil(number_of_initial_conditions/no_plot_rows))

fig, ax=plt.subplots(nrows=no_plot_rows, ncols=no_plot_cols)

for init_cond in np.arange(number_of_initial_conditions):

    all_time_output=np.ones([no_time_steps, N])*-1

    node_values=np.random.randint(2, size=N)

    new_node_values=np.ones(N)*-1

 #   print("node_values = ", node_values)

    for t in np.arange(no_time_steps):
    
        all_time_output[t, :]=node_values

        for sel_node in np.arange(N):

        #print("sel_node = ", sel_node)

            node_input_ids=np.where(node_connections[:, sel_node]==1)[0]

        #    print("node_input_ids = ", node_input_ids)

            node_input_values=node_values[node_input_ids]

         #   print("node_inputs = ", node_input_values)

            node_output=Calc_Output(node_input_values, int(node_rules[sel_node]))

          #  print("node_output = ", node_output)

            new_node_values[sel_node]=int(node_output)

        node_values=new_node_values.copy()

    #    print("node_values = ", node_values)
        
        

#    print("all_time_output")

#    print(all_time_output)

    ##############################################

    ##and plot it
    
    this_plot_row=int(np.floor(init_cond/no_plot_cols))
    
    this_plot_col=np.mod(init_cond, no_plot_rows)
    
    print(this_plot_row, ", ", this_plot_col)

    sns.heatmap(all_time_output, cmap="coolwarm", ax=ax[this_plot_row, this_plot_col], xticklabels='', yticklabels='', cbar=False)

plt.show()

save_int=np.random.randint(low=100, high=999)
    
fig.savefig(f"model_plots/boolean_network_evolution_{save_int}.png")
    
plt.close()






