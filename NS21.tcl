# sudo dpkg -i nam_1.14_amd64.deb
# for running: ns <file_name>.tcl

set ns [new Simulator]

set nf [open s1.nam w]
$ns namtrace-all $nf
set nf1 [open s1.tr w]
$ns trace-all $nf1

proc finish { } 
{
       global ns nf
       $ns flush-trace
	#Close the nam trace file
       close $nf
    #Close the event trace file
       close $nf1
    #Execute nam
       exec nam s1.nam & exit 0
}

set n0 [$ns node]
set n1 [$ns node]

$ns duplex-link $n0 $n1 1Mb 10ms DropTail

set udp0 [new Agent/UDP]
$ns attach-agent $n0 $udp0

set cbr0 [new Application/Traffic/CBR]
$cbr0 set packetSize_ 500
$cbr0 set interval_ 0.005
$cbr0 attach-agent $udp0

set null0 [new Agent/Null]
$ns attach-agent $n1 $null0

$ns connect $udp0 $null0

$ns at 0.5 "$cbr0 start"
$ns at 4.5 "$cbr0 stop"

$ns at 5.0 “finish”

$ns run



