# -*- coding: utf-8 -*-
# MIT License
# Upstream: https://gitee.com/huachengjun/hello-fly (Copyright (c) 2026 玩物励志科技)
# Pure-source reconstruction synced from upstream V4.0 by YangAI (mryangs.good@gmail.com)

import tcpClient, _thread
from time import sleep, time

class init:

    def __init__(self, port):
        self.cmdString = ""
        self.reqDict = {}
        self.ssi = 1
        self.ssiCnt = 0
        self.timer = time()
        self.ai = tcpClient.init(port=8004, timeOut=0.02)
        _thread.start_new_thread(self.run, ())
        self.runFunction("初始化")

    def run(self):
        while True:
            string = self.cmdString
            self.cmdString = "GET /poll HTTP/1.1"
            self.request(string)
            if time() - self.timer >= 1:
                self.timer = time()
                self.ssi = self.ssiCnt
                self.ssiCnt = 0
            sleep(0.02)

    def request(self, cmdString):
        request = self.ai.request(cmdString.encode("utf-8"))
        lines = request.decode("utf-8").splitlines()
        lens = len(lines)
        if lens:
            self.ssiCnt = self.ssiCnt + 1
            for i in range(lens):
                words = lines[i].split()
                self.reqDict[words[0]] = ""
                for j in range(1, len(words)):
                    self.reqDict[words[0]] = self.reqDict[words[0]] + ("" if j == 1 else " ") + words[j]

    def getKeyValue(self, key):
        sleep(0.1)
        try:
            value = self.reqDict[key]
        except:
            value = ""
        return value

    def runTTS(self, text):
        self.cmdString = "GET /TTS/" + text
        print("语音播报：" + text)
        sleep(0.1)

    def runFunction(self, function, mode=0):
        self.cmdString = "GET /aiCtrl/" + function
        sleep(0.5)
        self.reqDict["aiFinish"] = "false"

    def isPhotoOk(self):
        if self.getKeyValue("aiPhotoOk") == "true":
            return True
        return False

    def isComplete(self):
        if self.getKeyValue("aiFinish") == "true":
            return True
        return False

    def result(self, details):
        result = self.getKeyValue("aiResult/" + details)
        if details == "语音识别":
            self.reqDict["aiResult/语音识别"] = ""
        elif details != "文字内容":
            result = self.strToInt(result)
        return result

    def resultObject(self, num, details):
        result = self.getKeyValue("aiResultObject/" + str(num) + "/" + details)
        if details != "名称":
            result = self.strToInt(result)
        return result

    def strToInt(self, string):
        try:
            result = int(float(string))
        except:
            result = 0
        return result


if __name__ == "__main__":
    test = init()
    test.runFunction("文字识别")
