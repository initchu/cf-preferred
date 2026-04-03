import subprocess
import re
import platform

def get_ping_latency(ip):

    command = ['ping', '-n', '1', '-w', '1000', ip]
    
    try:
        output = subprocess.check_output(command, stderr=subprocess.STDOUT, shell=True).decode('gbk')
        match = re.search(r'(?:time|时间)[=<](\d+)', output)
        
        if match:
            return float(match.group(1))
        if "来自" in output or "Reply from" in output:
            return 999.0 # 标记为一个可排序的较大值
            
    except Exception:
        pass
    
    return float('inf')

def main():
    input_file = 'CF优选-all.txt'
    output_file = 'ping_results.txt'
    results = []

    print(f"正在读取 {input_file}")
    print("-" * 50)

    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            lines = [line.strip() for line in f if line.strip() and not line.startswith('[')]

        for line in lines:
            # 提取 IP
            raw_ip_part = line.split('#')[0]
            ip = raw_ip_part.split(':')[0].strip()
            
            latency = get_ping_latency(ip)
            
            # 实时输出
            status = f"{int(latency)}ms" if latency != float('inf') else "TIMEOUT"
            print(f"测试 IP: {ip:<20} | 延迟: {status}")
            
            results.append({
                'original_line': line,
                'latency': latency
            })

        # 排序：按延迟从小到大
        results.sort(key=lambda x: x['latency'])

        # 写入文件
        with open(output_file, 'w', encoding='utf-8') as f:
            for item in results:
                l_str = f"{int(item['latency'])}ms" if item['latency'] != float('inf') else "超时"
                f.write(f"{item['original_line']}|{l_str}\n")

        print("-" * 50)
        print(f"成功！结果已按延迟排序保存至: {output_file}")

    except FileNotFoundError:
        print(f"错误：找不到文件 {input_file}")

if __name__ == "__main__":
    main()