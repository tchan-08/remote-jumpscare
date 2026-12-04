import socket
import sys
import subprocess
import pygame

class Client:
    def __init__(self):
        self.connected: bool = False
