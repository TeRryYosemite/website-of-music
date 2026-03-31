<?php
use PHPMailer\PHPMailer\PHPMailer;
use PHPMailer\PHPMailer\Exception;

require 'vendor/autoload.php'; // 引入自动加载文件，确保 PHPMailer 类可用

if ($_SERVER["REQUEST_METHOD"] == "POST") {
    $name = htmlspecialchars($_POST['name']); // 清理输入，防止 XSS 攻击
    $email = htmlspecialchars($_POST['email']);
    $message = htmlspecialchars($_POST['message']);

    if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
        echo "无效的邮箱格式。"; // 检查邮箱格式是否有效
    } else {
        $mail = new PHPMailer(true); // 创建 PHPMailer 对象，并开启异常处理

        try {
            // 服务器设置
            $mail->isSMTP(); // 设置邮件发送协议为 SMTP
            $mail->Host       = 'smtp.qq.com'; // 指定主和备用 SMTP 服务器
            $mail->SMTPAuth   = true; // 启用 SMTP 认证
            $mail->Username   = '1654538841@qq.com'; // SMTP 用户名（你的 QQ 邮箱）
            $mail->Password   = 'mwrsuspskhqicaaa'; // SMTP 授权码，非邮箱登录密码
            $mail->SMTPSecure = 'ssl'; // 启用 SSL 加密
            $mail->Port       = 465; // SMTP 通信端口

            // 收件人设置
            $mail->setFrom('1654538841@qq.com', '网站消息'); // 设置发件人邮箱和名称
            $mail->addAddress('1654538841@qq.com', 'Joe User'); // 添加一个收件人
            $mail->addReplyTo($email, $name); // 添加回复地址

            // 邮件内容设置
            $mail->isHTML(true); // 将电子邮件格式设置为 HTML
            $mail->Subject = '来自网站的消息'; // 邮件主题
            $mail->Body    = "来自: $name<br>邮箱: $email<br>消息内容: $message"; // 邮件正文

            $mail->send(); // 发送邮件
            echo '消息发送成功！';
        } catch (Exception $e) {
            echo "消息发送失败。Mailer Error: {$mail->ErrorInfo}"; // 捕获并显示异常信息
        }
    }
} else {
    header('Location: 联系我们.html'); // 如果不是 POST 请求，则重定向回表单页面
}
?>