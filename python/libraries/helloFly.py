# -*- coding: utf-8 -*-
# MIT License
# Upstream: https://gitee.com/huachengjun/hello-fly (Copyright (c) 2026 玩物励志科技)
# Pure-source reconstruction synced from upstream V4.0 by YangAI (mryangs.good@gmail.com)

import os, driver
from math import sqrt
from struct import pack
from random import randint

class order(object):
    takeOff = 0
    flyMode = 1
    xySpeed = 2
    zSpeed = 3
    followLine = 4
    moveCtrl = 5
    moveSearchDot = 6
    moveSearchTag = 7
    moveSearchBlob = 8
    goTo = 9
    rotation = 10
    flyHigh = 11
    flipCtrl = 12
    ledCtrl = 13
    mvMode = 14
    magnetCtrl = 15
    servoCtrl = 16
    roleCtrl = 17
    lockDir = 18
    shootCtrl = 19
    switchCtrl = 20
    moveFollowTag = 21
    photographMode = 22
    goToTag = 23
    move = 24
    serServoCtrl = 25
    robotArmCtrl = 26
    robotArmRecord = 27
    robotArmFree = 28
    robotArmCover = 29
    setLocation = 30
    setTagDistance = 31
    setCenterOffset = 32
    cameraDeg = 33
    showStr = 34
    showCtrl = 35
    irSend = 36
    tofSwitch = 37
    horAround = 38
    verAround = 39
    sinAround = 40
    flyDir = 41
    subFlowSwitch = 42
    blobArea = 43
    fmaInit = 253
    flyCtrl = 254
    nullCmd = 255


class fly:

    def __init__(self, maxNum=1):
        print("HelloFly:2026-06-01")
        self.maxNum = maxNum
        self.repeatCountMax = 0
        self.port = driver.init(self.maxNum)
        self.timerStart = self.getTicks_sec()
        self.orderCount = [randint(1, 255) for _ in range(self.maxNum)]
        self.timeSec = [self.getTicks_sec() for _ in range(self.maxNum)]
        self.isDelay = [True for _ in range(self.maxNum)]
        self.packData = [bytearray() for _ in range(self.maxNum)]
        self.horSpeed = [100 for _ in range(self.maxNum)]
        self.verSpeed = [100 for _ in range(self.maxNum)]
        for id in range(self.maxNum):
            self.sendOrderPack(id, order.nullCmd, bytearray())
            if self.port.type == "MindPlus":
                self.sendOrderPack(id, order.fmaInit, bytearray())
            self.sleep(0.1)
        else:
            try:
                import helloAi
                self.ai = helloAi.init(self.port)
            except:
                pass

    def getTicks_sec(self):
        return self.port.getSec()

    def getTimer(self):
        return self.getTicks_sec() - self.timerStart

    def clearTimer(self):
        self.timerStart = self.getTicks_sec()

    def showText(self, id, string):
        nowTime = self.getTicks_sec()
        dT = nowTime - self.timeSec[id]
        self.timeSec[id] = nowTime
        print("---" + "%.2f" % dT + "s")
        print(string)

    def pyLink_pack(self, head, fun, buff):
        packData = bytearray([head, 0, fun])
        packData.extend(buff)
        packData[1] = len(packData) - 2
        sum = 0
        for temp in packData:
            sum = sum + temp
        else:
            packData.extend(pack("<B", sum % 256))
            return packData

    def sendOrderPack(self, id, cmd, pack):
        self.orderCount[id] = self.orderCount[id] + 1
        self.orderCount[id] = self.orderCount[id] % 256
        buff = bytearray([id, cmd, self.orderCount[id] % 256])
        buff = buff + pack
        dLen = 13 - len(buff)
        if dLen > 0:
            buff.extend(bytearray(dLen))
        self.packData[id] = self.pyLink_pack(187, 243, buff + buff + bytearray([100, 0]))
        self.port.write(self.packData[id])
        if self.port.type == "MindPlus":
            self.port.Tcp_WrietAndRead(self.pyLink_pack(170, 15, buff + buff + bytearray([100, 0])))

    def sendOrder(self, id, cmd, fmt, *args):
        self.sendOrderPack(id, cmd, pack(fmt, *args))

    def sleep(self, sec):
        self.port.run(sec)

    def setRepeatCountMax(self, max):
        self.repeatCountMax = max

    def waitOrderAck(self, id):
        if self.repeatCountMax == 0:
            return
        repeatCount = 0
        timerStart = self.getTicks_sec()
        while self.orderCount[id] != self.port.flyData.flySensor[id].orderCount:
            if self.getTicks_sec() - timerStart >= 1:
                repeatCount = repeatCount + 1
                if repeatCount <= self.repeatCountMax:
                    self.port.write(self.packData[id])
                    timerStart = self.getTicks_sec()
                    print(str(id) + " 号重发 " + str(repeatCount) + " 次...")
                else:
                    print(str(id) + " 号指令发送可能失败，请检查信号干扰情况！")
                    break
            self.sleep(0.1)

    def moveDelay(self, id):
        self.waitOrderAck(id)
        if self.isDelay[id]:
            self.sleep(1)
            dis = 100
            while dis > 10:
                self.sleep(0.1)
                dx = self.port.flyData.flySensor[id].locErr[0]
                dy = self.port.flyData.flySensor[id].locErr[1]
                dz = self.port.flyData.flySensor[id].locErr[2]
                dis = sqrt(dx * dx + dy * dy + dz * dz)
            self.sleep(1)

    def autoDelay(self, id, sec=0.1):
        self.waitOrderAck(id)
        if self.isDelay[id]:
            self.sleep(sec)

    def flyCtrl(self, id, mode):
        self.sendOrder(id, order.flyCtrl, "<B", mode)
        self.showText(id, "flyCtrl(" + str(id) + "," + str(mode) + ")")
        self.autoDelay(id, 3)

    def takeOff(self, id, high):
        high = int(high + 0.5)
        self.sendOrder(id, order.takeOff, "<h2B2h", high, 50, 0, 0, 0)
        self.showText(id, "takeOff(" + str(id) + "," + str(high) + ")")
        self.autoDelay(id, 3 + high / 100)

    def setAutoDelay(self, id, auto):
        self.isDelay[id] = auto
        self.showText(id, "setAutoDelay(" + str(id) + "," + str(auto) + ")")

    def subFlowSwitch(self, id, mode):
        self.sendOrder(id, order.subFlowSwitch, "<B", mode)
        self.showText(id, "subFlowSwitch(" + str(id) + "," + str(mode) + ")")
        self.autoDelay(id)

    def flyMode(self, id, mode):
        self.sendOrder(id, order.flyMode, "<B", mode)
        self.showText(id, "flyMode(" + str(id) + "," + str(mode) + ")")
        self.autoDelay(id)

    def setCenterOffset(self, id, offset):
        self.sendOrder(id, order.setCenterOffset, "<2h", offset[0], offset[1])
        self.showText(id, "setCenterOffset(" + str(id) + ",[" + str(offset[0]) + "," + str(offset[1]) + "])")
        self.autoDelay(id)

    def setLocation(self, id, loc):
        self.sendOrder(id, order.setLocation, "<2h", loc[0], loc[1])
        self.showText(id, "setLocation(" + str(id) + ",[" + str(loc[0]) + "," + str(loc[1]) + "])")
        self.autoDelay(id)

    def setTagDistance(self, id, distance):
        self.sendOrder(id, order.setTagDistance, "<h", distance)
        self.showText(id, "setTagDistance(" + str(id) + "," + str(distance) + ")")
        self.autoDelay(id)

    def xySpeed(self, id, speed):
        speed = int(speed + 0.5)
        self.horSpeed[id] = speed
        self.sendOrder(id, order.xySpeed, "<h", speed)
        self.showText(id, "xySpeed(" + str(id) + "," + str(speed) + ")")
        self.autoDelay(id)

    def zSpeed(self, id, speed):
        speed = int(speed + 0.5)
        self.verSpeed[id] = speed
        self.sendOrder(id, order.zSpeed, "<h", speed)
        self.showText(id, "zSpeed(" + str(id) + "," + str(speed) + ")")
        self.autoDelay(id)

    def move(self, id, mode, loc):
        loc[0] = int(loc[0] + 0.5)
        loc[1] = int(loc[1] + 0.5)
        loc[2] = int(loc[2] + 0.5)
        self.sendOrder(id, order.move, "<B3h", mode, int(loc[0]), int(loc[1]), int(loc[2]))
        self.showText(id, "move(" + str(id) + "," + str(mode) + ",[" + str(loc[0]) + "," + str(loc[1]) + "," + str(loc[2]) + "])")
        self.moveDelay(id)

    def moveCtrl(self, id, dir, distance):
        if dir > 6:
            distance = int(distance * 0.7071 + 0.5)
        else:
            distance = int(distance + 0.5)
        self.sendOrder(id, order.moveCtrl, "<Bh", dir, distance)
        self.showText(id, "moveCtrl(" + str(id) + "," + str(dir) + "," + str(distance) + ")")
        self.moveDelay(id)

    def moveSearchDot(self, id, dir, distance):
        if dir > 6:
            distance = int(distance * 0.7071 + 0.5)
        else:
            distance = int(distance + 0.5)
        self.sendOrder(id, order.moveSearchDot, "<Bh", dir, distance)
        self.showText(id, "moveSearchDot(" + str(id) + "," + str(dir) + "," + str(distance) + ")")
        self.moveDelay(id)

    def moveSearchBlob(self, id, dir, distance, blob):
        if dir > 6:
            distance = int(distance * 0.7071 + 0.5)
        else:
            distance = int(distance + 0.5)
        self.sendOrder(id, order.moveSearchBlob, "<Bh6b", dir, distance, blob[0], blob[1], blob[2], blob[3], blob[4], blob[5])
        self.showText(id, "moveSearchDot(" + str(id) + "," + str(dir) + "," + str(distance) + ",[" + str(blob[0]) + "," + str(blob[1]) + "," + str(blob[2]) + "," + str(blob[3]) + "," + str(blob[4]) + "," + str(blob[5]) + "])")
        self.moveDelay(id)

    def moveSearchTag(self, id, dir, distance, tagID):
        if dir > 6:
            distance = int(distance * 0.7071 + 0.5)
        else:
            distance = int(distance + 0.5)
        self.sendOrder(id, order.moveSearchTag, "<Bhh", dir, distance, tagID)
        self.showText(id, "moveSearchTag(" + str(id) + "," + str(dir) + "," + str(distance) + "," + str(tagID) + ")")
        self.moveDelay(id)

    def moveFollowTag(self, id, dir, distance, tagID):
        if dir > 6:
            distance = int(distance * 0.7071 + 0.5)
        else:
            distance = int(distance + 0.5)
        self.sendOrder(id, order.moveFollowTag, "<Bhh", dir, distance, tagID)
        self.showText(id, "moveFollowTag(" + str(id) + "," + str(dir) + "," + str(distance) + "," + str(tagID) + ")")
        self.moveDelay(id)

    def goTo(self, id, loc):
        loc[0] = int(loc[0] + 0.5)
        loc[1] = int(loc[1] + 0.5)
        loc[2] = int(loc[2] + 0.5)
        self.sendOrder(id, order.goTo, "<3h", loc[0], loc[1], loc[2])
        self.showText(id, "goTo(" + str(id) + ",[" + str(loc[0]) + "," + str(loc[1]) + "," + str(loc[2]) + "])")
        self.moveDelay(id)

    def goToTag(self, id, tagID, high):
        high = int(high + 0.5)
        self.sendOrder(id, order.goToTag, "<2h", tagID, high)
        self.showText(id, "goToTag(" + str(id) + "," + str(tagID) + "," + str(high) + ")")
        self.moveDelay(id)

    def rotation(self, id, angle):
        angle = int(angle + 0.5)
        self.sendOrder(id, order.rotation, "<h", angle)
        self.showText(id, "rotation(" + str(id) + "," + str(angle) + ")")
        self.autoDelay(id, 1 + abs(angle) / 30)

    def flyDir(self, id, angle):
        self.sendOrder(id, order.flyDir, "<h", angle)
        self.showText(id, "flyDir(" + str(id) + "," + str(angle) + ")")
        self.autoDelay(id, 1)

    def flyHigh(self, id, high):
        high = int(high + 0.5)
        self.sendOrder(id, order.flyHigh, "<h", high)
        self.showText(id, "flyHigh(" + str(id) + "," + str(high) + ")")
        self.moveDelay(id)

    def tofSwitch(self, id, mode):
        self.sendOrder(id, order.tofSwitch, "<B", mode)
        self.showText(id, "tofSwitch(" + str(id) + "," + str(mode) + ")")
        self.autoDelay(id)

    def flipCtrl(self, id, dir, cir):
        self.sendOrder(id, order.flipCtrl, "<2B", dir, cir)
        self.showText(id, "flipCtrl(" + str(id) + "," + str(dir) + "," + str(cir) + ")")
        self.autoDelay(id, 2)

    def ledCtrl(self, id, mode, color):
        color[0] = int(color[0] + 0.5)
        color[1] = int(color[1] + 0.5)
        color[2] = int(color[2] + 0.5)
        self.sendOrder(id, order.ledCtrl, "<4B", mode, color[0], color[1], color[2])
        self.showText(id, "ledCtrl(" + str(id) + "," + str(mode) + ",[" + str(color[0]) + "," + str(color[1]) + "," + str(color[2]) + "])")
        self.autoDelay(id)

    def closeLed(self, id):
        self.sendOrder(id, order.ledCtrl, "<4B", 0, 0, 0, 0)
        self.showText(id, str(id) + "号关闭灯光")
        self.autoDelay(id)

    def mvCheckMode(self, id, mode):
        self.sendOrder(id, order.mvMode, "<B6bh", mode, 0, 0, 0, 0, 0, 0, 0)
        self.showText(id, "mvCheckMode(" + str(id) + "," + str(mode) + ")")
        self.autoDelay(id)

    def mvCheckTag(self, id, tagID):
        self.sendOrder(id, order.mvMode, "<B6bh", 6, 0, 0, 0, 0, 0, 0, tagID)
        self.showText(id, "mvCheckTag(" + str(id) + "," + str(tagID) + ")")
        self.autoDelay(id)

    def mvCheckBlob(self, id, type, blob):
        self.sendOrder(id, order.mvMode, "<B6bh", type, blob[0], blob[1], blob[2], blob[3], blob[4], blob[5], 0)
        self.showText(id, "mvCheckBlob(" + str(id) + ",[" + str(blob[0]) + "," + str(blob[1]) + "," + str(blob[2]) + "," + str(blob[3]) + "," + str(blob[4]) + "," + str(blob[5]) + "])")
        self.autoDelay(id)

    def mvBlobArea(self, id, minArea, maxArea):
        self.sendOrder(id, order.blobArea, "<2L", minArea, maxArea)
        self.showText(id, "mvBlobArea(" + str(id) + "," + str(minArea) + "," + str(maxArea) + ")")
        self.autoDelay(id)

    def shootCtrl(self, id, mode):
        self.sendOrder(id, order.shootCtrl, "<B", mode)
        self.showText(id, "shootCtrl(" + str(id) + "," + str(mode) + ")")
        self.autoDelay(id)

    def magnetCtrl(self, id, mode):
        self.sendOrder(id, order.magnetCtrl, "<B", mode)
        self.showText(id, "magnetCtrl(" + str(id) + "," + str(mode) + ")")
        self.autoDelay(id)

    def servoCtrl(self, id, angle):
        angle = int(angle + 0.5)
        self.sendOrder(id, order.servoCtrl, "<B", angle)
        self.showText(id, "servoCtrl(" + str(id) + "," + str(angle) + ")")
        self.autoDelay(id, 0.5)

    def lockDir(self, id, mode):
        self.sendOrder(id, order.lockDir, "<B", mode)
        self.showText(id, "lockDir(" + str(id) + "," + str(mode) + ")")
        self.autoDelay(id)

    def roleCtrl(self, id, string):
        strBuf = string.encode("utf-8")
        strLen = len(strBuf)
        if strLen < 11:
            self.sendOrderPack(id, order.roleCtrl, strBuf)
            self.showText(id, "roleCtrl(" + str(id) + ',"' + string + '")')
            self.autoDelay(id)
        else:
            self.showText(id, "发送失败：字符超过10字节")

    def cameraDeg(self, id, deg):
        self.sendOrder(id, order.cameraDeg, "<h", deg)
        self.showText(id, "cameraDeg(" + str(id) + "," + str(deg) + ")")
        self.autoDelay(id, 0.5)

    def photographMode(self, id, mode):
        self.port.flyData.photo.id = id
        self.sendOrder(id, order.photographMode, "<B", mode)
        self.showText(id, "photographMode(" + str(id) + "," + str(mode) + ")")
        self.autoDelay(id)
        self.port.flyData.photo.isOk = False

    def irSend(self, id, mode, data):
        self.sendOrder(id, order.irSend, "<5B", mode, data[0], data[1], data[2], data[3])
        self.showText(id, "irSend(" + str(id) + "," + str(mode) + ",[" + hex(data[0]) + "," + hex(data[1]) + "," + hex(data[2]) + "," + hex(data[3]) + "])")
        self.autoDelay(id)

    def showStr(self, id, x, y, string, scal):
        buf = pack("<3B", x, y, scal)
        strBuf = string.encode("utf-8")
        strLen = len(strBuf)
        if strLen <= 7:
            self.sendOrderPack(id, order.showStr, buf + strBuf)
            self.showText(id, "showStr(" + str(id) + "," + str(x) + "," + str(y) + ',"' + string + '",' + str(scal) + ")")
            self.autoDelay(id)
        else:
            self.showText(id, "显示失败：字符超过7字节")

    def showCtrl(self, id, mode):
        self.sendOrder(id, order.showCtrl, "<B", mode)
        self.showText(id, "showCtrl(" + str(id) + "," + str(mode) + ")")
        self.autoDelay(id)

    def horAround(self, id, type, cx, cy, angle, speed):
        self.sendOrder(id, order.horAround, "<B3hB", type, cx, cy, angle, speed)
        self.showText(id, "horAround(" + str(id) + "," + str(type) + "," + str(cx) + "," + str(cy) + "," + str(angle) + "," + str(speed) + ")")
        self.moveDelay(id)

    def verAround(self, id, type, dist, high, angle, speed):
        self.sendOrder(id, order.verAround, "<B3hB", type, dist, high, angle, speed)
        self.showText(id, "verAround(" + str(id) + "," + str(type) + "," + str(dist) + "," + str(high) + "," + str(angle) + "," + str(speed) + ")")
        self.moveDelay(id)

    def sinAround(self, id, dir0, dir1, start, stop, dLen, dHigh, speed):
        self.sendOrder(id, order.sinAround, "<2B3h2B", dir0, dir1, start, stop, dLen, dHigh, speed)
        self.showText(id, "sinAround(" + str(id) + "," + str(dir0) + "," + str(dir1) + "," + str(start) + "," + str(stop) + "," + str(dLen) + "," + str(dHigh) + "," + str(speed) + ")")
        self.moveDelay(id)

    def isOnlineMode(self):
        return self.port.type == "MindPlus"

    def photoOk(self):
        return self.port.flyData.photo.isOk

    def isPhotoOk(self):
        return self.photoOk()

    def getKeyPress(self, id):
        if self.port.flyData.keyPressId == id:
            return True
        return False

    def isMvCheck(self, id, mode):
        return self.port.flyData.flySensor[id].mv.flag & 1 << mode != 0

    def isMvCheckLine(self, id, dir):
        return self.port.flyData.flySensor[id].mv.flag & 1 << dir != 0

    def getObsDistance(self, id, dir):
        return round(self.port.flyData.flySensor[id].obs_dist[dir], 1)

    def getFlySensor(self, id, type):
        if type == "tagID":
            return self.port.flyData.flySensor[id].mv.tagId
        if type == "qrCode":
            return self.port.flyData.flySensor[id].qrCode
        if type == "brCode":
            return self.port.flyData.flySensor[id].brCode
        if type == "rol":
            return round(self.port.flyData.flySensor[id].imu[0], 1)
        if type == "pit":
            return round(self.port.flyData.flySensor[id].imu[1], 1)
        if type == "yaw":
            return round(self.port.flyData.flySensor[id].imu[2], 1)
        if type == "loc_x":
            return round(self.port.flyData.flySensor[id].loc[0], 1)
        if type == "loc_y":
            return round(self.port.flyData.flySensor[id].loc[1], 1)
        if type == "loc_z":
            return round(self.port.flyData.flySensor[id].loc[2], 1)
        if type == "err_x":
            return round(self.port.flyData.flySensor[id].locErr[0], 1)
        if type == "err_y":
            return round(self.port.flyData.flySensor[id].locErr[1], 1)
        if type == "err_z":
            return round(self.port.flyData.flySensor[id].locErr[2], 1)
        if type == "vol":
            return round(self.port.flyData.flySensor[id].vol, 2)

    def getBlobResult(self, id, type):
        if type == "s":
            return self.port.flyData.flySensor[id].mv.blob_s
        if type == "w":
            return self.port.flyData.flySensor[id].mv.blob_w
        if type == "h":
            return self.port.flyData.flySensor[id].mv.blob_h
        if type == "n":
            return self.port.flyData.flySensor[id].mv.blob_n

    def getRoleNews(self, id, type):
        if type == "details":
            return self.port.flyData.flySensor[id].news
        if type == "id":
            return self.port.flyData.flySensor[id].newsCount

    def clearRoleNews(self, id):
        self.port.flyData.flySensor[id].news = ""

    def clearConsole(self):
        try:
            os.system("cls")
            self.sleep(0.1)
        except:
            pass

    def switchCtrl(self, id, mode):
        self.sendOrder(id, order.switchCtrl, "<B", mode)
        self.showText(id, "switchCtrl(" + str(id) + "," + str(mode) + ")")
        self.autoDelay(id)

    def getScaleWeight(self, id):
        return self.port.flyData.flySensor[id].scale_weight

    def getShootResult(self, id, type):
        if type == "number":
            return self.port.flyData.flySensor[id].laserTarget_count
        if type == "result":
            return self.port.flyData.flySensor[id].laserTarget_result
        if type == "x":
            return self.port.flyData.flySensor[id].laserTarget_x
        if type == "y":
            return self.port.flyData.flySensor[id].laserTarget_y

    def serServoCtrl(self, id, index, value, time):
        self.sendOrder(id, order.serServoCtrl, "<B2h", index, value, time)
        self.showText(id, "serServoCtrl(" + str(id) + "," + str(index) + "," + str(value) + "," + str(time) + ")")
        self.autoDelay(id, time * 0.001)

    def robotArmCtrl(self, id, index, time):
        self.sendOrder(id, order.robotArmCtrl, "<Bh", index, time)
        self.showText(id, "robotArmCtrl(" + str(id) + "," + str(index) + "," + str(time) + ")")
        self.autoDelay(id, time * 0.001)

    def robotArmCover(self, id, index):
        self.sendOrder(id, order.robotArmCover, "<B", index)
        self.showText(id, "robotArmCover(" + str(id) + "," + str(index) + ")")
        self.autoDelay(id)

    def robotArmRecord(self, id, mode):
        self.sendOrder(id, order.robotArmRecord, "<B", mode)
        self.showText(id, "robotArmRecord(" + str(id) + "," + str(mode) + ")")
        self.autoDelay(id)


if __name__ == "__main__":
    fh = fly()
    fh.roleCtrl(0, str("hello"))
    fh.sleep(1)
