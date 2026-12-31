# -*- coding: utf-8 -*-
# MIT License
# Upstream: https://gitee.com/huachengjun/hello-fly (Copyright (c) 2026 玩物励志科技)
# Pure-source reconstruction synced from upstream V4.0 by YangAI (mryangs.good@gmail.com)

import sys
import _thread
import flyData
from time import sleep

MindPlus = 0
ESP32 = 1
mPython = 2
Pico = 3

try:
    import uos
    from utime import ticks_ms
    sysname = uos.uname().sysname
    if sysname == "esp32":
        driverType = ESP32
    elif sysname == "rp2":
        driverType = Pico
except Exception as e:
    from time import time
    driverType = MindPlus


class Rx(object):
    head = 0
    len = 0
    date = []
    cnt = 0
    state = 0
    buff = []
    fps = 0
    fpsCnt = 0


class init:

    def __init__(self, flyNum=1):
        self.vcpRx = Rx()
        self.uartRx = Rx()
        self.flyData = flyData.init(flyNum)
        self.loop1Hz = self.getSec()
        if driverType == ESP32:
            from machine import UART, Pin
            self.uart = UART(2, 500000)
            self.uartEnable = True
            self.type = "ESP32"
        elif driverType == mPython:
            from machine import UART, Pin
            self.uart = UART(1, baudrate=500000, tx=(Pin.P16), rx=(Pin.P15))
            self.uartEnable = True
            self.type = "mPython"
        elif driverType == Pico:
            from machine import UART, Pin
            self.uart = UART(1, baudrate=500000, tx=(Pin(4)), rx=(Pin(5)))
            self.uartEnable = True
            self.type = "Pico"
        else:
            import tcpClient
            from mySerial import vcp
            self.tcp = tcpClient.init(port=8003)
            sleep(0.5)
            self.uart = vcp()
            if self.uart.device:
                self.uartEnable = True
            else:
                self.uartEnable = False
            self.type = "MindPlus"
        if self.uartEnable:
            _thread.start_new_thread(self.Receive_Thread, ())
            print("准备就绪，开始起飞\n")
        else:
            sys.exit(1)

    def getSec(self):
        if driverType == MindPlus:
            return time()
        else:
            return ticks_ms() * 0.001

    def write(self, buff):
        self.uart.write(buff)

    def Receive_Prepare(self, data, rxPack):
        if rxPack.state == 0:
            if data == 170 or data == 187:
                rxPack.state = 1
                rxPack.head = data
        elif rxPack.state == 1:
            if data > 0 and data < 30:
                rxPack.state = 2
                rxPack.len = data
                rxPack.cnt = 0
            else:
                rxPack.state = 0
        elif rxPack.state == 2:
            rxPack.date.append(data)
            rxPack.cnt = rxPack.cnt + 1
            if rxPack.cnt >= rxPack.len:
                rxPack.state = 3
        elif rxPack.state == 3:
            rxPack.state = 0
            rxPack.date.append(data)
            self.Receive_Anl(rxPack)
            rxPack.date = []
        else:
            rxPack.state = 0

    def Receive_Anl(self, rxPack):
        sum = 0
        sum = rxPack.head + rxPack.len
        for temp in rxPack.date:
            sum = sum + temp

        sum = (sum - rxPack.date[rxPack.len]) % 256
        if sum != rxPack.date[rxPack.len]:
            return
        rxPack.fpsCnt = rxPack.fpsCnt + 1
        if rxPack.head == 170:
            self.flyData.Receive_Anl(rxPack)

    def Receive_Thread(self):
        while True:
            packUart = self.uart.read(self.uart.any())
            size = len(packUart)
            for i in range(size):
                self.Receive_Prepare(packUart[i], self.uartRx)

            self.Tcp_WrietAndRead(packUart)
            nowTime = self.getSec()
            if nowTime - self.loop1Hz >= 0.999:
                self.loop1Hz = nowTime
                self.vcpRx.fps = self.vcpRx.fpsCnt
                self.uartRx.fps = self.uartRx.fpsCnt
                self.vcpRx.fpsCnt = 0
                self.uartRx.fpsCnt = 0
            sleep(0.002)

    def Tcp_WrietAndRead(self, pack):
        if driverType == MindPlus:
            packVcp = self.tcp.request(pack)
            if packVcp != None:
                size = len(packVcp)
                for i in range(size):
                    self.Receive_Prepare(packVcp[i], self.vcpRx)

                self.uart.write(packVcp)

    def run(self, time=-1):
        if time >= 0:
            sleep(time)
        else:
            print("程序运行完毕！")
            sleep(1)
