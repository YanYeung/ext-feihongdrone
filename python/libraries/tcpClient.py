# -*- coding: utf-8 -*-
# MIT License
# Upstream: https://gitee.com/huachengjun/hello-fly (Copyright (c) 2026 玩物励志科技)
# Pure-source reconstruction synced from upstream V4.0 by YangAI (mryangs.good@gmail.com)

import socket
import threading


class init:
    def __init__(self, port=8003, timeOut=0):
        self.reqLock = threading.Lock()
        try:
            self.tcp_client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.tcp_client.settimeout(0.1)
            self.tcp_client.connect(("localhost", port))
            self.tcp_client.settimeout(timeOut)
        except Exception as e:
            pass

    def request(self, date):
        self.reqLock.acquire()
        try:
            self.tcp_client.send(date)
            recv = self.tcp_client.recv(65535)
        except Exception as e:
            recv = bytearray()
        self.reqLock.release()
        return recv
