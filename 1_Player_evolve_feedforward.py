# -*- coding: utf-8 -*-
"""
Created on Mon Oct 13 14:45:06 2025

@author: total
"""

import os
import pickle
import neat
import visualize
import hashlib
from cards2 import Sim
GLOBAL_SEED = 123456
runs_per_net = 3
simulation_seconds = 100
def stable_seed(genome_key, run, global_seed, generation_number):
    s = f"{genome_key}-{generation_number}-{run}-{global_seed}".encode()
    return int(hashlib.sha256(s).hexdigest()[:8], 16)

def eval_genome(genome, config, generation_number):
    net = neat.nn.FeedForwardNetwork.create(genome, config)
    
    fitnesses = []

    for runs in range(runs_per_net):
        sim = Sim(seed = stable_seed(genome.key, runs, GLOBAL_SEED, generation_number))
    
        while sim.t < simulation_seconds:
            
            
            inputs = sim.get_scaled_state()
            net_output = net.activate(inputs)
            colors = net_output[28:]
            action_scores = net_output[:28]
            
            sorted_actions = sorted(
                range(len(action_scores)),
                key=lambda i: action_scores[i],
                reverse=True
)
            sorted_colors = sorted(
                range(len(colors)),
                key=lambda i: colors[i],
                reverse=True)
            action_taken = False

            for action in sorted_actions:
                if sim.check_legality(action, colors):
                    sim.step(action, sorted_colors[0], sorted_colors[1], sorted_colors[2])
                    action_taken = True
                    break

            if not action_taken:
                sim.skip()
            
           
        fitness = sim.get_fitness()    
        fitnesses.append(fitness)
    return sum(fitnesses)/runs_per_net


def eval_genomes(genomes, config):
    if not hasattr(eval_genomes, "generation_number"):
        eval_genomes.generation_number = 0
    eval_genomes.generation_number += 1
    for genome_id, genome in genomes:
        genome.fitness = eval_genome(genome, config, eval_genomes.generation_number)
        
        
def run():
    local_dir = os.path.dirname(__file__)
    config_path = os.path.join(local_dir, 'Neat_Configuration.txt')
    config = neat.Config(neat.DefaultGenome, neat.DefaultReproduction,
                         neat.DefaultSpeciesSet, neat.DefaultStagnation,
                         config_path)
    
    pop = neat.Population(config)
    stats = neat.StatisticsReporter()
    pop.add_reporter(stats)
    pop.add_reporter(neat.StdOutReporter(True))

    
    winner = pop.run(eval_genomes, 100)

    # Save the winner.
    with open('SplendorWinner', 'wb') as f:
        pickle.dump(winner, f)
        
    print(winner.fitness)
    
    visualize.plot_stats(stats, ylog=False, view=True, filename="1Player-fitness.svg")
    visualize.plot_species(stats, view=True, filename="1Player-speciation.svg")
    
    ''' hopefully I find a way to automate the names, but it won't be that bad to do them
    manually
    node_names = {}
    visualize.draw_net(config, winner, True, node_names=node_names)

    visualize.draw_net(config, winner, view=True, node_names=node_names,
                       filename="winner-feedforward.gv")
    visualize.draw_net(config, winner, view=True, node_names=node_names,
                       filename="winner-feedforward-enabled.gv", show_disabled=False)
    visualize.draw_net(config, winner, view=True, node_names=node_names,
                       filename="winner-feedforward-enabled-pruned.gv", show_disabled=False, prune_unused=True)
    '''
if __name__ == '__main__':
    run()
