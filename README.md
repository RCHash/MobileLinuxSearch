## Mobile Linux Search Tool
### Table of Contents
1. [Overview](#1-overview)
2. [Features](#2-features)
3. [Built With](#3-built-with)
4. [Contact](#4-contact)
5. [Acknowledgements](#5-acknowledgements)
### 1. Overview
If you ever got tired of being under constant big tech surveillance, a great device to have is a De-Googled phone (an umbrella term for a phone that's not under heavy influence from Google and other big tech companies).

The problem is that current development of operating systems compatible with such devices takes a long time mainly due to the hardware manufacturers' lack of collaboration.

Given this and the myriad of different hardware pieces devices use out there, it's fair to say that it's difficult to find a mobile phone OS that's compatible with your device. Not necessarily because there are few initiatives of the sort, but because they vary their focus on different devices (so that they can make effective progress) and the information regarding their compatibility is often times hard to find.

This is a CLI tool for searching the most likely best Linux-based OS for your mobile device. It searches either online or offline (if you've already made an online search) for the best matches for a given device name.

Usage is as follows:
```bash
# in the file's directory, run
python3 mobile_linux_search.py device_name online_search_boolean
```
The `device name` can be a string of any length and doesn't need to be between quotes or double quotes. The `online_search_boolean` is a boolean (i.e., `true` or `false`) determining whether the tool will search for its results online (if `true`) or not (if `false`).
### 2. Features
The tool encompasses the following steps:
1. Internet connection test;
2. Fetching data from the official websites or checking whether there are previously stored local files with the data
3. Checking what the best options for each OS alternative are;
4. Filters the given device name string from among the best options;
5. Outputs a dictionary with the best options that fit the string;
6. Stores the results on local files for further use;

It searches for the best matches from among:
1. Mobian;
2. Ubuntu Touch;
3. Mobile NixOS;
4. SailfishOS;
5. Nura OS (formerly knwon as PostmarketOS);
6. Manjaro ARM;
7. Lineage OS;
8. Graphene OS;
9. /e/ OS;
### 3. Built With
This project was built with Python. The third-party libraries and packages are:
1. requests (open source);
2. pandas (open source);
3. bs4 (open source);
4. datetime (open source);
5. sys (open source);
6. json (open source);

It should work well with Python 3.8 and above.
### 4. Contact
You can find contact information [here](https://rchash.github.io/rc-portfolio.github.io/).
### 5. Acknowledgements
None.