# General Overview

I use this repository to conduct experiments related to Gaussian processes

## File Structure

models: contains kernels, gaussian processes, deep gaussian processes (WIP)

experiments: contains notebooks for experiments

## Mathematical Background

### Gaussian process regression

A GP is a collection of random variables, any finite number of which have a joint Gaussian distribution
Here the collection of random variables are function values f(x), one for each possible input x in the chosen domain

It is defined by a mean function that describes the expectation of function values f(x) at a given input x and covariance function that describes the covariance between two function values f(x) and f(x') at two given inputs x and x'

#### prior

The mean function and covariance function are used to define a prior distribution over functions

#### posterior

Updating the distribution with Bayes' rule allows us to condition function values on observed data

#### inference

### kernels

#### squared-exponential (RBF)

#### polynomial

#### Matern-class