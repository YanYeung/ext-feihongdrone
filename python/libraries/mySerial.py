# -*- coding: utf-8 -*-
# MIT License
# Upstream: https://gitee.com/huachengjun/hello-fly (Copyright (c) 2026 玩物励志科技)
# Pure-source reconstruction synced from upstream V4.0 by YangAI (mryangs.good@gmail.com)

import serial
import serial.tools.list_ports
import threading


class vcp:
    def __init__(self):
        self.device = False
        self.writeLock = threading.Lock()
        self.readLock = threading.Lock()
        ports = serial.tools.list_ports.comports()
        for p in ports:
            if "VID:PID=0483:5740" in p.hwid or "VID:PID=1209:ABD1" in p.hwid:
                self.device = p.device
                self.speed = 500000
                break
        if not self.device:
            for p in ports:
                if "VID:PID=10C4:EA60" in p.hwid:
                    self.device = p.device
                    self.speed = 921600
                    break
        if self.device:
            try:
                self.usart = serial.Serial(self.device, self.speed, timeout=0, write_timeout=None)
            except Exception as e:
                print("串口打开异常，请尝试重启编队软件或者直接关闭编队软件！")
                self.device = False
        else:
            print("找不到串口设备,请检查遥控器是否成功连接到电脑！")

    def write(self, pack):
        self.writeLock.acquire()
        try:
            self.usart.write(pack)
        except Exception as e:
            print("串口数据发送异常：", e)
        self.writeLock.release()

    def read(self, size=1):
        self.readLock.acquire()
        try:
            result = self.usart.read(size=size)
        except Exception as e:
            print("串口数据接收异常：", e)
            result = bytearray()
        self.readLock.release()
        return result

    def any(self):
        try:
            return self.usart.inWaiting()
        except Exception as e:
            print("串口数据访问异常：", e)
            return 0

    def writeStr(self, str):
        self.usart.write(str.encode("utf-8"))
