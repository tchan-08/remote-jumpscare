from enum import Enum
import socket
import sys
import subprocess
import pygame

class Status(Enum):
    IDLE = 1
    JUMPSCARE = 2

class Client:
    def __init__(self):
        self.connected: bool = False
        self.image: str | None = None
        self.status: Status = Status.IDLE
        
        
