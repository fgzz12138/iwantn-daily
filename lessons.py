"""Reviewed, read-only teaching material. Models cannot author commands."""
from datetime import date
M='https://man7.org/linux/man-pages/man8/'
IP='https://www.learnlinux.tv/how-to-use-the-ip-command-in-linux-a-beginners-guide/'
NIC='https://www.youtube.com/watch?v=6iHpIrRfbYk'
RACK='https://www.youtube.com/watch?v=yFSDB1BatrQ'
# Title, task, term, tool, manual, companion video, choice pair, sample pair, explanation pair, team note pair.
BANK=[
('Ubuntu 装好后，IP 落在哪张网卡？','交付表要求主机管理地址为 192.0.2.25/24，接口为 eno1。先看地址所在的那一行。','接口名由系统识别，线缆标签由人维护。把 IP、接口名和物理口一一对照，才能看出接线和配置是否一致。','ip -br -4 addr show','ip-address',IP,
 ['地址在预期接口上','地址在另一张网卡上'],
 ['eno1  UP  192.0.2.25/24\neno2  UP  198.51.100.8/24','eno1  UP  198.51.100.8/24\neno2  UP  192.0.2.25/24'],
 ['eno1 的地址和前缀均符合表格，下一步再核对路由。','eno2 拿到了目标地址。先复核物理口和 MAC 映射，暂时别交换网线。'],
 ['The expected address is on eno1.','The expected address appears on eno2. Please verify the port mapping.']),
('灯亮了，为什么还是走错网口？','目标是存储地址 198.51.100.40，团队预期通过 eno2 访问。直接查看内核为这个目标选的路。','dev 后面是出口接口，src 后面是本次选择的源地址。路由查询不会发出测试包，也不能证明对端可达。','ip route get 198.51.100.40','ip-route',IP,
 ['符合预期，出口为 eno2','路由选了另一张网卡'],
 ['198.51.100.40 dev eno2 src 198.51.100.10','198.51.100.40 via 192.0.2.1 dev eno1 src 192.0.2.25'],
 ['目标直连 eno2。要验证存储服务还需单独检查。','via 表示下一跳。这里经 eno1 走网关，先核对地址和更具体的路由。'],
 ['The kernel selected eno2 for the storage destination.','The storage route uses eno1 via the gateway. Is that intended?']),
('风扇在转，主机口有链路吗？','BMC 正常，交换机同事想知道主机网卡的链路状态。看物理口 eno1 的驱动报告。','ethtool 后面跟接口名即可读取状态。Link detected 只能说明驱动当前是否报告链路，无法单独确认是哪一端的问题。','ethtool eno1','ethtool',NIC,
 ['网卡检测到链路','当前未检测到链路'],
 ['Speed: 10000Mb/s\nDuplex: Full\nLink detected: yes','Speed: Unknown!\nDuplex: Unknown! (255)\nLink detected: no'],
 ['可以继续核对地址和路由。链路存在并不保证 SSH 可用。','对照端口标签并请对端确认状态，不能直接认定模块损坏。'],
 ['The host reports link at 10 Gb/s.','The host reports no link. Please check the switch port status.']),
('有 IP 和网关，SSH 在监听吗？','假设团队指定了 TCP 22，服务器有 192.0.2.25 这个 IPv4。查看本机监听地址。','ss 显示套接字。-l 只列监听项，-n 保持数字端口，-t 选择 TCP，-4 限定 IPv4。未列出进程名时无法判断具体程序。','ss -4lnt','ss',IP,
 ['所有本机 IPv4 地址都在监听这个端口','这个监听项只接收回环地址的连接'],
 ['LISTEN  0  128  0.0.0.0:22  0.0.0.0:*','LISTEN  0  128  127.0.0.1:22  0.0.0.0:*'],
 ['0.0.0.0 是通配绑定。还需要核对防火墙和路径。','127.0.0.1 只供本机使用。核对服务绑定与其他监听项。'],
 ['Port 22 is listening on all local IPv4 addresses.','The displayed port 22 listener is bound to loopback only.']),
('交换机端口和网卡名称怎么对上？','交付表里 eno1 的 MAC 最后两位是 25。这里只看独立物理口当前使用的地址。','link/ether 后面是当前链路层地址。绑定、虚拟化或改写地址都可能影响对应关系，要结合资产表和对端记录。','ip link show dev eno1','ip-link',IP,
 ['当前 MAC 与表格一致','当前 MAC 需要重新核对'],
 ['2: eno1: <UP,LOWER_UP> mtu 1500\n   link/ether 02:00:00:00:00:25','2: eno1: <UP,LOWER_UP> mtu 1500\n   link/ether 02:00:00:00:00:52'],
 ['末尾 25 符合示例。如果要确认实际设备，请对照完整地址。','52 与表格不符，先查资产记录和接口映射。'],
 ['The current MAC suffix matches the port sheet.','The MAC suffix differs from the port sheet. Please verify the mapping.']),
('两端都写了 Jumbo Frame 吗？','存储网的接口规划要求 MTU 9000。这次先检查主机端 eno2 的设置。','MTU 表示接口可承载的最大传输单元。端点数值一致也不能证明整条路径都支持相同大小。','ip link show dev eno2','ip-link',IP,
 ['主机端符合 9000 的规划','主机端与规划不符'],
 ['3: eno2: <UP,LOWER_UP> mtu 9000 state UP','3: eno2: <UP,LOWER_UP> mtu 1500 state UP'],
 ['本机设为 9000。下一步要和团队核对中间设备及对端。','1500 小于 9000。先确认目标接口和规划版本，不要直接改生产配置。'],
 ['The host MTU matches 9000. End-to-end support is unverified.','The host MTU is 1500, while the plan says 9000.']),
('同网段的邻居找到了吗？','本机尝试联系直连网关后，查看 IPv4 邻居表，判断地址解析是否成功。','邻居表记录同一链路上 IP 和链路层地址的关系。FAILED 表示这次解析失败，不能凭此判断网关已经关机。','ip neigh show dev eno1','ip-neighbour',IP,
 ['近期确认过邻居可达','这次地址解析失败'],
 ['192.0.2.1 lladdr 02:00:00:00:00:01 REACHABLE','192.0.2.1 FAILED'],
 ['能看到链路层地址和 REACHABLE。外部网络仍需另外验证。','先请网络同事核对 VLAN、网关地址和对应的交换机端口。'],
 ['The gateway neighbor is marked reachable.','Neighbor resolution failed for the gateway. Could we verify the VLAN?']),
('带内正常，为什么域名打不开？','假设主机使用 systemd-resolved。查看 eno1 当前的 DNS 设置，规划指定服务器为 192.0.2.53。','DNS 把名字解析成地址。resolvectl status 展示设置，这条命令不会验证一次真实的域名查询。','resolvectl status eno1','https://www.freedesktop.org/software/systemd/man/latest/resolvectl.html',IP,
 ['当前 DNS 符合规划','当前选中的 DNS 与规划不同'],
 ['Link 2 (eno1)\nCurrent DNS Server: 192.0.2.53','Link 2 (eno1)\nCurrent DNS Server: 198.51.100.53'],
 ['数值匹配，仍要区分域名、解析结果和服务本身。','先核对是否有其他链路或自动配置提供了不同的 DNS。'],
 ['The current per-link DNS server matches the plan.','The selected DNS server differs from the documented address.']),
('换过网卡，Linux 看见驱动了吗？','团队请你从本机的 PCI 列表判断这张网卡是否已有驱动在用。','lspci 列出 PCI 设备。-k 显示实际使用的内核驱动和可用模块。设备可见、驱动绑定与线缆有链路是三个不同问题。','lspci -k','lspci',NIC,
 ['节选显示了正在使用的驱动','节选只列出了候选模块'],
 ['Ethernet controller: Intel Corporation X710\n  Kernel driver in use: i40e\n  Kernel modules: i40e','Ethernet controller: Intel Corporation X710\n  Kernel modules: i40e'],
 ['in use 表示设备已绑定该驱动。下一步再看网口是否出现。','仅有 modules 不能证明已经绑定，先看完整输出。'],
 ['The adapter is using the i40e driver.','The excerpt lists a module but does not confirm the active driver.']),
('GPU 有几张，先数哪一层？','假设交付单要求 8 张 GPU。团队让你核对当前驱动能列出多少块物理 GPU。','nvidia-smi -L 列出 GPU。这里使用普通物理机的模拟节选，只统计以 GPU 开头的行，MIG 实例不能当成额外的物理卡。','nvidia-smi -L','https://docs.nvidia.com/deploy/nvidia-smi/index.html',RACK,
 ['可见数量符合交付单','驱动可见数量少于交付单'],
 ['\n'.join('GPU %d: NVIDIA B300'%i for i in range(n)) for n in (8,7)],
 ['编号从 0 到 7，总共 8 张。数量一致仍不能证明每张卡都健康。','编号从 0 到 6，共 7 张。先确认运行环境，再与硬件清单和驱动记录交叉核对。'],
 ['The driver lists all eight expected GPUs.','The driver lists seven GPUs. The inventory expects eight.']),
('Linux 的默认出口指向哪里？','规划要求默认流量经 192.0.2.1，出口为 eno1。先读主路由表中的默认项。','default 表示没有更具体匹配时使用的路由。via 指向下一跳网关，dev 指向本机出口。策略路由可能另选路由表。','ip -4 route show default','ip-route',IP,
 ['网关与出口都符合规划','默认项走了其他出口'],
 ['default via 192.0.2.1 dev eno1 metric 100','default via 198.51.100.1 dev eno2 metric 100'],
 ['主表符合规划。特定目标仍可用路由查询核对。','网关与接口都不同，先确认团队是否有意分流。'],
 ['The main default route matches the plan.','The main default route points to a different interface.']),
('为什么两张网卡的 UP 含义不同？','对照主机网卡的标志，检查驱动有没有报告底层链路。','尖括号中的 UP 表示管理员启用接口，LOWER_UP 表示驱动报告底层链路就绪。两者可以同时成立，也可能只有前者。','ip -br link show dev eno1','https://www.kernel.org/doc/html/latest/networking/operstates.html',NIC,
 ['管理员已启用，底层链路也有报告','管理员已启用，但没有载波'],
 ['eno1 UP 02:00:00:00:00:25 <UP,LOWER_UP>','eno1 DOWN 02:00:00:00:00:25 <NO-CARRIER,UP>'],
 ['下一步可以核对地址，不能据此确认应用可达。','保留输出，按端口映射和对端状态继续核对。'],
 ['The interface is up and reports carrier.','The interface is enabled but reports no carrier.'])
]
def lesson(d):
    offset=(d-date(2026,12,14)).days
    n=offset%len(BANK)
    t,task,why,cmd,ref,video,opts,samples,notes,english=BANK[n]
    return dict(title=t,task=task,why=why,cmd=cmd,ref=ref if ref.startswith('https://') else M+ref+'.8.html',
                video=video,choices=opts,samples=samples,notes=notes,english=english,first=(n+offset//len(BANK))%2)
