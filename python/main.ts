
//% color="#0000FF" iconWidth=40 iconHeight=35
namespace feihongdrone
{
    //% block="初始化[num]台无人机" blockType="command"
    //% num.defl="1"
    export function init(parameter: any, block: any)
    {
        var value0 = parameter.num.code;
        Generator.addImport('from helloFly import fly');
        Generator.addCode(`fh = fly(${value0})`);
    }

    //% block="运行线程[name]" blockType="command"
    //% name.defl=" "
    export function newThread(parameter: any, block: any)
    {
        var threadName = parameter.name.code.replace(/\(.*?\)/, ""); //去除括号包括内容;
        Generator.addImport('from _thread import start_new_thread');
        Generator.addCode(`start_new_thread(${threadName},())`);
    }

    //% block="等待[sec]秒" blockType="command"
    //% sec.defl="1"
    export function sleep(parameter: any, block: any)
    {
        var value0 = parameter.sec.code;
        Generator.addCode(`fh.sleep(${value0})`);
    }

    //% block="等待直到[bool]" blockType="command"
    //% bool.shadow="boolean" bool.defl=""
    export function whileNot(parameter: any, block: any)
    {
        var value0 = parameter.bool.code;
        Generator.addCode(`while not (${value0}):\n\tfh.sleep(0.01)`);
    }

    //% block="在线运行模式" blockType="boolean"
    export function isOnlineMode(parameter: any, block: any)
    {
        Generator.addCode(`fh.isOnlineMode()`);
    }

    //% block="按键[id]被按下" blockType="boolean"
    //% id.defl="0"
    export function getKeyPressId(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        Generator.addCode(`fh.getKeyPress(${value0})`);
    }

    //% block="最大重发次数[len]" blockType="command"
    //% len.defl="0"
    export function setRepeatCountMax(parameter: any, block: any)
    {
        var value0 = parameter.len.code;
        Generator.addCode(`fh.setRepeatCountMax(${value0})`);
    }

    //% block="清空控制台" blockType="command"
    export function clearConsole(parameter: any, block: any)
    {
        Generator.addCode(`fh.clearConsole()`);
    }

    //% block="计时器清零" blockType="command"
    export function clearTimer(parameter: any, block: any)
    {
        Generator.addCode(`fh.clearTimer()`);
    }

    //% block="计时器" blockType="reporter"
    export function getTimeSec(parameter: any, block: any)
    {
        Generator.addCode(`fh.getTimer()`);
    }

    //% block="---"
    export function noteSep1() {}

    //% block="[id][mode]" blockType="command"
    //% id.defl=0
    //% mode.shadow="dropdown" mode.options="flyCtrl"
    export function flyCtrl(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.mode.code;
        Generator.addCode(`fh.flyCtrl(${value0},${value1})`);
    }

    //% block="[id]起飞[high]厘米" blockType="command"
    //% id.defl=0
    //% high.shadow="range" high.params.min=0 high.params.max=300 high.defl=100
    export function takeOff(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.high.code;
        Generator.addCode(`fh.takeOff(${value0},${value1})`);
    }

    //% block="[id][switch]自动等待" blockType="command"
    //% id.defl=0
    //% switch.shadow="dropdown" switch.options="switch"
    export function autoDelay(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.switch.code;
        Generator.addCode(`fh.setAutoDelay(${value0},${value1})`);
    }

    //% block="[id][switch]侧面光流" blockType="command"
    //% id.defl=0
    //% switch.shadow="dropdown" switch.options="switch1"
    export function subFlowSwitch(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.switch.code;
        Generator.addCode(`fh.subFlowSwitch(${value0},${value1})`);
    }

    //% block="[id]切换为[mode]模式" blockType="command"
    //% id.defl=0
    //% mode.shadow="dropdown" mode.options="flyMode"
    export function flyMode(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.mode.code;
        Generator.addCode(`fh.flyMode(${value0},${value1})`);
    }

    //% block="[id]调整重心偏移([x],[y])" blockType="command"
    //% id.defl=0 x.defl=0 y.defl=0
    export function setCenterOffset(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.x.code;
        var value2 = parameter.y.code;
        Generator.addCode(`fh.setCenterOffset(${value0},[${value1},${value2}])`);
    }

    //% block="[id]设置当前位置为([x],[y])" blockType="command"
    //% id.defl=0 x.defl=0 y.defl=0
    export function setLocation(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.x.code;
        var value2 = parameter.y.code;
        Generator.addCode(`fh.setLocation(${value0},[${value1},${value2}])`);
    }

    //% block="[id]设置标签间距为[distance]厘米" blockType="command"
    //% id.defl=0
    //% distance.defl=50
    export function setTagDistance(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.distance.code;
        Generator.addCode(`fh.setTagDistance(${value0},${value1})`);
    }

    //% block="[id]水平速度[speed]厘米/秒" blockType="command"
    //% id.defl=0
    //% speed.shadow="range" speed.params.min=0 speed.params.max=200 speed.defl=100
    export function xySpeed(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.speed.code;
        Generator.addCode(`fh.xySpeed(${value0},${value1})`);
    }

    //% block="[id]垂直速度[speed]厘米/秒" blockType="command"
    //% id.defl=0
    //% speed.shadow="range" speed.params.min=0 speed.params.max=200 speed.defl=100
    export function zSpeed(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.speed.code;
        Generator.addCode(`fh.zSpeed(${value0},${value1})`);
    }

    //% block="---"
    export function noteSep2() {}

    //% block="[id]向[dir]飞[distance]厘米" blockType="command"
    //% id.defl=0 distance.defl=100
    //% dir.shadow="dropdown" dir.options="dir1"
    export function moveCtrl(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.dir.code;
        var value2 = parameter.distance.code;
        Generator.addCode(`fh.moveCtrl(${value0},${value1},${value2})`);
    }

    //% block="[id]向[dir]飞[distance]厘米,寻找黑色色块" blockType="command"
    //% id.defl=0 distance.defl=100
    //% dir.shadow="dropdown" dir.options="dir1"
    export function moveSearchDot(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.dir.code;
        var value2 = parameter.distance.code;
        Generator.addCode(`fh.moveSearchDot(${value0},${value1},${value2})`);
    }

    //% block="[id]向[dir]飞[distance]厘米,寻找色块([L_L],[L_H],[A_L],[A_H],[B_L],[B_H])" blockType="command"
    //% id.defl=0 distance.defl=100 L_L.defl=0 L_H.defl=0 A_L.defl=0 A_H.defl=0 B_L.defl=0 B_H.defl=0 
    //% dir.shadow="dropdown" dir.options="dir1"
    export function moveSearchBlob(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.dir.code;
        var value2 = parameter.distance.code;
        var value3 = parameter.L_L.code;
        var value4 = parameter.L_H.code;
        var value5 = parameter.A_L.code;
        var value6 = parameter.A_H.code;
        var value7 = parameter.B_L.code;
        var value8 = parameter.B_H.code;
        Generator.addCode(`fh.moveSearchBlob(${value0},${value1},${value2},[${value3},${value4},${value5},${value6},${value7},${value8}])`);
    }

    //% block="[id]向[dir]飞[distance]厘米,寻找[tagID]号标签" blockType="command"
    //% id.defl=0 distance.defl=100 tagID.defl=0
    //% dir.shadow="dropdown" dir.options="dir1"
    export function moveSearchTag(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.dir.code;
        var value2 = parameter.distance.code;
        var value3 = parameter.tagID.code;
        Generator.addCode(`fh.moveSearchTag(${value0},${value1},${value2},${value3})`);
    }

    //% block="[id]向[dir]飞[distance]厘米,跟随[tagID]号标签" blockType="command"
    //% id.defl=0 distance.defl=100 tagID.defl=0
    //% dir.shadow="dropdown" dir.options="dir1"
    export function moveFollowTag(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.dir.code;
        var value2 = parameter.distance.code;
        var value3 = parameter.tagID.code;
        Generator.addCode(`fh.moveFollowTag(${value0},${value1},${value2},${value3})`);
    }

    //% block="[id]从[type]位置移动([x],[y],[z])" blockType="command"
    //% id.defl=0 x.defl=0 y.defl=0 z.defl=0
    //% type.shadow="dropdown" type.options="moveType"
    export function move(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.type.code;
        var value2 = parameter.x.code;
        var value3 = parameter.y.code;
        var value4 = parameter.z.code;
        Generator.addCode(`fh.move(${value0},${value1},[${value2},${value3},${value4}])`);
    }

    //% block="[id]直达[tagID]号标签,高度[high]厘米" blockType="command"
    //% id.defl=0 tagID.defl=0 high.defl=100
    export function goToTag(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.tagID.code;
        var value2 = parameter.high.code;
        Generator.addCode(`fh.goToTag(${value0},${value1},${value2})`);
    }

    //% block="[id]直达([x],[y],[z])" blockType="command"
    //% id.defl=0 x.defl=0 y.defl=0 z.defl=0
    export function goTo(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.x.code;
        var value2 = parameter.y.code;
        var value3 = parameter.z.code;
        Generator.addCode(`fh.goTo(${value0},[${value1},${value2},${value3}])`);
    }

    //% block="---"
    export function noteSep3() {}

    //% block="[id]水平环绕[type]坐标[X][Y]角度[A]速度[S]厘米/秒" blockType="command"
    //% id.defl=0 X.defl=0 Y.defl=0 A.defl=360 S.defl=50
    //% type.shadow="dropdown" type.options="coordType"
    export function horAround(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.type.code;
        var value2 = parameter.X.code;
        var value3 = parameter.Y.code;
        var value4 = parameter.A.code;
        var value5 = parameter.S.code;
        Generator.addCode(`fh.horAround(${value0},${value1},${value2},${value3},${value4},${value5})`);
    }

    //% block="[id]垂直环绕[dir]方向[D][Z]角度[A]速度[S]厘米/秒" blockType="command"
    //% id.defl=0 D.defl=50 Z.defl=100 A.defl=360 S.defl=50
    //% dir.shadow="dropdown" dir.options="aroundDir0"
    export function verAround(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.dir.code;
        var value2 = parameter.D.code;
        var value3 = parameter.Z.code;
        var value4 = parameter.A.code;
        var value5 = parameter.S.code;
        Generator.addCode(`fh.verAround(${value0},${value1},${value2},${value3},${value4},${value5})`);
    }

    //% block="[id]正弦环绕[dir0][dir1]方向，从[A0]度到[A1]度，周期长度[L]厘米，振幅大小[H]厘米，速度[S]厘米/秒" blockType="command"
    //% id.defl=0 A0.defl=0 A1.defl=360 L.defl=200 H.defl=50 S.defl=50
    //% dir0.shadow="dropdown" dir0.options="aroundDir0"
    //% dir1.shadow="dropdown" dir1.options="aroundDir1"
    export function sinAround(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.dir0.code;
        var value2 = parameter.dir1.code;
        var value3 = parameter.A0.code;
        var value4 = parameter.A1.code;
        var value5 = parameter.L.code;
        var value6 = parameter.H.code;
        var value7 = parameter.S.code;
        Generator.addCode(`fh.sinAround(${value0},${value1},${value2},${value3},${value4},${value5},${value6},${value7})`);
    }

    //% block="---"
    export function noteSep4() {}

    //% block="[id]自转[angle]度" blockType="command"
    //% id.defl=0 angle.defl=360
    export function rotation(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.angle.code;
        Generator.addCode(`fh.rotation(${value0},${value1})`);
    }

    //% block="[id]航向[angle]度" blockType="command"
    //% id.defl=0 angle.shadow="range" angle.defl=0 angle.params.min=-180 angle.params.max=180
    export function flyDir(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.angle.code;
        Generator.addCode(`fh.flyDir(${value0},${value1})`);
    }

    //% block="[id]高度[high]厘米" blockType="command"
    //% id.defl=0 high.defl=100
    export function flyHigh(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.high.code;
        Generator.addCode(`fh.flyHigh(${value0},${value1})`);
    }

    //% block="[id]激光定高[mode]" blockType="command"
    //% id.defl=0
    //% mode.shadow="dropdown" mode.options="switch"
    export function tofSwitch(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.mode.code;
        Generator.addCode(`fh.tofSwitch(${value0},${value1})`);
    }

    //% block="[id]向[dir]翻滚[cir]圈" blockType="command"
    //% id.defl=0 cir.defl=1
    //% dir.shadow="dropdown" dir.options="dir0"
    export function flipCtrl(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.dir.code;
        var value2 = parameter.cir.code;
        Generator.addCode(`fh.flipCtrl(${value0},${value1},${value2})`);
    }

    //% block="[id]灯光[mode]颜色[color]" blockType="command"
    //% id.defl=0 cir.defl=1
    //% mode.shadow="dropdown" mode.options="ledMode"
    //% color.shadow="colorPalette" color.defl="#0f0"
    export function ledCtrl(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.mode.code;

        if (parameter.mode.code=="3")
        {
            Generator.addCode(`fh.ledCtrl(${value0},0,[0,0,0])`);
        }
        else
        {
            let color=parameter.color.code; //获取传进来的值

            var r = 0;
            var g = 0;
            var b = 0;
            try {
                if ( color.length == 8 ) {//分别截取RGB值然后转换为数字值
                    r = parseInt(color.substring(2, 4), 16);
                    g = parseInt(color.substring(4, 6), 16);
                    b = parseInt(color.substring(6, 8), 16);
                }
            } catch(e) {
                return '';
            }
    
            Generator.addCode(`fh.ledCtrl(${value0},${value1},[${r},${g},${b}])`);
        }
    }

    //% block="---"
    export function noteSep5() {}

    //% block="[id]检测[mvMode]" blockType="command"
    //% id.defl=0
    //% mvMode.shadow="dropdown" mvMode.options="mvMode"
    export function mvCheckMode(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.mvMode.code;
  
        Generator.addCode(`fh.mvCheckMode(${value0},${value1})`);
    }

    //% block="[id]检测[tagID]号标签" blockType="command"
    //% id.defl=0 tagID.defl=0
    export function mvCheckTag(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.tagID.code;
  
        Generator.addCode(`fh.mvCheckTag(${value0},${value1})`);
    }

    //% block="[id]检测[type]([L_L],[L_H],[A_L],[A_H],[B_L],[B_H])" blockType="command"
    //% id.defl=0 L_L.defl=0 L_H.defl=0 A_L.defl=0 A_H.defl=0 B_L.defl=0 B_H.defl=0 
    //% type.shadow="dropdown" type.options="blobType"
    export function mvCheckBlob(parameter: any, block: any)
    {
        var type = parameter.type.code;
        var value0 = parameter.id.code;
        var value1 = parameter.L_L.code;
        var value2 = parameter.L_H.code;
        var value3 = parameter.A_L.code;
        var value4 = parameter.A_H.code;
        var value5 = parameter.B_L.code;
        var value6 = parameter.B_H.code;
        Generator.addCode(`fh.mvCheckBlob(${value0},${type},[${value1},${value2},${value3},${value4},${value5},${value6}])`);
    }

    //% block="[id]检测面积([minArea],[maxArea])" blockType="command"
    //% id.defl=0 minArea.defl=0 maxArea.defl=0
    export function mvBlobArea(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.minArea.code;
        var value2 = parameter.maxArea.code;
  
        Generator.addCode(`fh.mvBlobArea(${value0},${value1},${value2})`);
    }

    //% block="[id]检测到[dir]方有线" blockType="boolean"
    //% id.defl=0
    //% dir.shadow="dropdown" dir.options="mvFlag1"
    export function isMvCheckLine(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.dir.code;
  
        Generator.addCode(`fh.isMvCheckLine(${value0},${value1})`);
    }

    //% block="[id]检测到[mvFlag]" blockType="boolean"
    //% id.defl=0
    //% mvFlag.shadow="dropdown" mvFlag.options="mvFlag0"
    export function isMvCheck(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.mvFlag.code;
  
        Generator.addCode(`fh.isMvCheck(${value0},${value1})`);
    }

    //% block="---"
    export function noteSep6() {}

    //% block="[id][mode]机头方向" blockType="command"
    //% id.defl=0
    //% mode.shadow="dropdown" mode.options="lockMode"
    export function lockDir(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.mode.code;
  
        Generator.addCode(`fh.lockDir(${value0},${value1})`);
    }

    //% block="[id][mode]发射激光" blockType="command"
    //% id.defl=0
    //% mode.shadow="dropdown" mode.options="shootMode"
    export function shootCtrl(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.mode.code;
  
        Generator.addCode(`fh.shootCtrl(${value0},${value1})`);
    }

    //% block="[id][mode]电磁铁" blockType="command"
    //% id.defl=0
    //% mode.shadow="dropdown" mode.options="switch"
    export function magnetCtrl(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.mode.code;
  
        Generator.addCode(`fh.magnetCtrl(${value0},${value1})`);
    }

    //% block="[id]舵机[angle]度" blockType="command"
    //% id.defl=0
    //% angle.shadow="range" angle.params.min=0 angle.params.max=180 angle.defl=0
    export function servoCtrl(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.angle.code;
        Generator.addCode(`fh.servoCtrl(${value0},${value1})`);
    }

    //% block="[id][dir]方障碍物的距离" blockType="reporter"
    //% id.defl=0
    //% dir.shadow="dropdown" dir.options="mvFlag1"
    export function getObsDistance(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.dir.code;
  
        Generator.addCode(`fh.getObsDistance(${value0},${value1})`);
    }

    //% block="[id]色块的[type]" blockType="reporter"
    //% id.defl=0
    //% type.shadow="dropdown" type.options="blobResult"
    export function getBlobResult(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.type.code;
  
        Generator.addCode(`fh.getBlobResult(${value0},"${value1}")`);
    }

    //% block="[id][sensor]" blockType="reporter"
    //% id.defl=0
    //% sensor.shadow="dropdown" sensor.options="flySensor"
    export function getFlySensor(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.sensor.code;
  
        Generator.addCode(`fh.getFlySensor(${value0},"${value1}")`);
    }

    //% block="---"
    export function noteSep7() {}

   //% block="[id][mode]电子开关" blockType="command"
    //% id.defl=0
    //% mode.shadow="dropdown" mode.options="switch"
    export function switchCtrl(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.mode.code;
  
        Generator.addCode(`fh.switchCtrl(${value0},${value1})`);
    }

    //% block="[id]电子秤读数" blockType="reporter"
    //% id.defl=0
    export function getScaleWeight(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
  
        Generator.addCode(`fh.getScaleWeight(${value0})`);
    }

    //% block="[id]射击[shoot]" blockType="reporter"
    //% id.defl=0
    //% shoot.shadow="dropdown" shoot.options="shootResult"
    export function getShootResult(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.shoot.code;
  
        Generator.addCode(`fh.getShootResult(${value0},"${value1}")`);
    }

    //% block="[id]发送[str]" blockType="command"
    //% id.defl=0
    //% str.shadow="string" str.defl="hello"
    export function roleCtrl(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.str.code;
  
        Generator.addCode(`fh.roleCtrl(${value0},str(${value1}))`);
    }

    //% block="[id]消息[type]" blockType="reporter"
    //% id.defl=0
    //% type.shadow="dropdown" type.options="news"
    export function getRoleNews(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.type.code;
  
        Generator.addCode(`fh.getRoleNews(${value0},"${value1}")`);
    }

    //% block="[id]清除消息" blockType="command"
    //% id.defl=0
    export function clearRoleNews(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
  
        Generator.addCode(`fh.clearRoleNews(${value0})`);
    }

    //% block="---"
    export function noteSep8() { }


    //% block="[id]镜头[deg]度" blockType="command"
    //% id.defl=0 deg.defl=0
    export function cameraDeg(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.deg.code;
    
        Generator.addCode(`fh.cameraDeg(${value0},${value1})`);
    }

    //% block="[id][photoMode][savePhotoMode]" blockType="command"
    //% id.defl=0
    //% photoMode.shadow="dropdown" photoMode.options="photoMode"
    //% savePhotoMode.shadow="dropdown" savePhotoMode.options="savePhotoMode"
    export function photographMode(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parseInt(parameter.photoMode.code);
        var value2 = parseInt(parameter.savePhotoMode.code);
        var value3 = value1 + value2 * 0x80;
        Generator.addCode(`fh.photographMode(${value0},${value3})`);
    }

    //% block="[id]回传保存的照片" blockType="command"
    //% id.defl=0
    export function returnAllPhotos(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        Generator.addCode(`fh.photographMode(${value0},6)`);
    }

    //% block="图片回传成功" blockType="boolean"
    export function photoOk(parameter: any, block: any)
    {
        Generator.addCode(`fh.photoOk()`);
    }

    //% block="---"
    export function noteSep9() { }

    //% block="[id]红外[irMode]协议发送([data0],[data1],[data2],[data3])" blockType="command"
    //% id.defl=0 data0.defl=12 data1.defl=34 data2.defl=56 data3.defl=78 
    //% irMode.shadow="dropdown" irMode.options="irMode"
    export function irSend(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.irMode.code;
        var value2 = parameter.data0.code;
        var value3 = parameter.data1.code;
        var value4 = parameter.data2.code;
        var value5 = parameter.data3.code;
        Generator.addCode(`fh.irSend(${value0},${value1},[${value2},${value3},${value4},${value5}])`);
    }

    //% block="[id]OLED在([x],[y])显示字符串[str]放大[scal]倍" blockType="command"
    //% id.defl=0 x.defl=0 y.defl=0 str.shadow="string" str.defl="ABC123" scal.defl=1
    export function showStr(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.x.code;
        var value2 = parameter.y.code;
        var value3 = parameter.str.code;
        var value4 = parameter.scal.code;
        Generator.addCode(`fh.showStr(${value0},${value1},${value2},str(${value3}),${value4})`);
    }

    //% block="[id]OLED显示[showMode]" blockType="command"
    //% id.defl=0
    //% showMode.shadow="dropdown" showMode.options="showMode"
    export function showCtrl(parameter: any, block: any)
    {
        var value0 = parameter.id.code;
        var value1 = parameter.showMode.code;
        Generator.addCode(`fh.showCtrl(${value0},${value1})`);
    }

    //% block="---"
    export function noteSep10() {}

    //% block="AI识别[function]并且[mode]" blockType="command"
    //% function.defl="文字" function.shadow="string"
    //% mode.shadow="dropdown" mode.options="aiPhotoMode"
    export function aiRunFunction(parameter: any, block: any)
    {
        var value0 = parameter.function.code;
        var value1 = parameter.mode.code;
        Generator.addCode(`fh.ai.runFunction(${value0},${value1})`);
    }

    //% block="AI识别完成" blockType="boolean"
    export function aiIsComplete(parameter: any, block: any)
    {
        Generator.addCode(`fh.ai.isComplete()`);
    }

    //% block="AI照片读取完成" blockType="boolean"
    export function aiIsPhotoOk(parameter: any, block: any)
    {
        Generator.addCode(`fh.ai.isPhotoOk()`);
    }

    //% block="AI识别到的目标数量" blockType="reporter"
    export function aiResult(parameter: any, block: any)
    {
        Generator.addCode(`fh.ai.result("物体个数")`);
    }

    //% block="第[num]个目标的[details]" blockType="reporter"
    //% num.defl=1
    //% details.shadow="dropdown" details.options="objectDetails"
    export function aiResultObject(parameter: any, block: any)
    {
        var value0 = parameter.num.code;
        var value1 = parameter.details.code;
        Generator.addCode(`fh.ai.resultObject(${value0},"${value1}")`);
    }

    //% block="AI语音播报[text]" blockType="command"
    //% text.defl="编程无人机" text.shadow="string" 
    export function aiRunTTS(parameter: any, block: any)
    {
        var value0 = parameter.text.code;
        Generator.addCode(`fh.ai.runTTS(${value0})`);
    }

    //% block="AI语音识别结果" blockType="reporter"
    export function aiResultSTT(parameter: any, block: any)
    {
        Generator.addCode(`fh.ai.result("语音识别")`);
    }

    //% block="---"
    export function noteSep11() {}

    //% block="程序结束" blockType="command"
    export function end(parameter: any, block: any)
    {
        Generator.addCode(`fh.sleep(-1)`);
    }
}
