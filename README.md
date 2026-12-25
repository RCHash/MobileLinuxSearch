## Mobile Linux Search Tool
### Table of Contents
1. [The Problem](#1-the-problem)
2. [Discovery](#2-discovery)
3. [Exploration](#3-exploration)
4. [The Solution](#4-the-solution)
    1. [Overview](#41-overview)
    2. [Features](#42-features)
    3. [Built With](#43-built-with)
5. [Contact](#5-contact)
6. [Acknowledgements](#6-acknowledgements)
### 1. The Problem
Telemetry, fingerprinting, limitations on what you can install on and remove from your mobile device, surveillance, bloatware, spyware, and who-knows-what-else is done to your mobile device and to your privacy by the operating system installed on it.

To an average person, all this might go unnoticed. But if you're at least a slightly more advanced user, or if you're just a little bit more worried about your privacy, you've already noticed that Big Tech has their eyes and ears all over your data, and their hands tightly gripping on your device and limiting what you can do with it.
### 2. Discovery
As one might imagine, recovering one's privacy from Big Tech and setting one's mobile device free are no easy tasks, and there's no single solution for the matter.

You might 'root' your mobile device, but that raises a lot of red flags on your mobile device for the Big Tech who 'owns' the operating system, which may increase monitoring on it. Also, 'rooting' doesn't really allow you to recover your data privacy, for the source code is still largely closed source. And although you can do more stuff with a 'rooted' mobile device, it still doesn't allow you to set the system free from the influence of its 'owner'.

A better option would be to change the operaing system itself to a better one. This way, you'd greatly remove most of the problems mentioned above. The problem is how. Of course, building an OS from the ground up is unfeasible for most mortals and requires a great deal of effort and time that most people don't have available.

Therefore, the remaining option is to find a suitable OS that could substitute the on on your mobile device.
### 3. Exploration
As it turns out, there are many initiatives aiming to do just that in one way or another: building an operating system for mobile devices independently from Big Techs. Some of them need to be filtered out, though, and there are many reasons for that:
1. Some are simply no longer maintained (such as LineOS);
2. Some are fairly closed source and are basically a different flavor of Android (such as Replicant and CalyxOS);
3. Some don't have any information on their compatibility (such as PureOS/Librem), which is a show-stopper, as not caring for compatibility is a sign of not caring for the privacy enthusiasts;
4. Some are too cryptic about their compatibilities (such as Arch Linux ARM and Tizen OS);

This leaves us with a reasonable short list of about 9 different operating systems (see below).

Another problem is that current development of operating systems compatible with mobile devices takes a long time. This is mainly due to the hardware manufacturers' lack of collaboration (not unlike the desktop's case, but this one is far older and, therefore, with more and better compatibility breakthroughs).

Given this and the myriad of different hardware pieces mobile devices use out there, it's fair to say that it's difficult to find a mobile device OS that's compatible with your device. Not necessarily because there are few initiatives of the sort, but because they vary their focus on different devices (so that they can make effective progress) and the information regarding their compatibility is often times hard to find.

If you'd like to figure out which of these is compatible to your device, it would likely take you a few hours to go through the relevant pages of each of these 9 operating systems in order to understand which ones would be a good fit. If you are to do this every now and then to new mobile devices or simply to check whether there's been progress in the development of compatibility to your specific device, it would consume a lot of time and effort just to check on the compatibility.
### 4. The Solution
A great way to reduce that time to a few minutes per attempt is having your computer do the heavy lifting for you. This can easily be done with a bit of web scraping and data organization.
#### 4.1. Overview
If you ever got tired of being under constant big tech surveillance, a great device to have is a De-Googled phone (an umbrella term for a phone that's not under heavy influence from Google and other big tech companies).

This is a CLI tool for searching the most likely best Linux-based OS for your mobile device. It searches either online or offline (if you've already made an online search before on this device) for the best matches for a given device name.

Usage is as follows:
```bash
# in the file's directory, run
python3 mobile_linux_search.py device_name online_search_boolean
```
The `device name` can be a string of any length and doesn't need to be between quotes or double quotes. The `online_search_boolean` is a boolean (i.e., `true` or `false`) determining whether the tool will search for its results online (if `true`) or not (if `false`).
#### 4.2. Features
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
#### 4.3. Built With
This project was built with Python. The third-party libraries and packages are:
1. requests (open source);
2. pandas (open source);
3. bs4 (open source);
4. datetime (open source);
5. sys (open source);
6. json (open source);

It should work well with Python 3.8 and above.
### 5. Contact
You can find contact information [here](https://rchash.github.io/rc-portfolio.github.io/).
### 6. Acknowledgements
None.