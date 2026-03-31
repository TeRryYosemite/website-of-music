<?php
if ($_SERVER["REQUEST_METHOD"] == "POST") {
    // 获取登录表单提交的数据
    $username = $_POST["username"]; // 修改字段名称为 username
    $password = $_POST["password"];

    // 在此处添加验证逻辑（例如，检查用户是否存在于数据库中并验证密码）

    // 假设数据库中有一个 users 表，包含 username 和 hashed_password 列
    // 请根据你的数据库结构和验证逻辑进行适当修改

    $servername = "localhost";
    $db_username = "root"; // 修改变量名称
    $db_password = "root";
    $dbname = "test1";

    // 创建数据库连接
    $conn = new mysqli($servername, $db_username, $db_password, $dbname);

    // 检测连接是否成功
    if ($conn->connect_error) {
        die("连接失败：" . $conn->connect_error);
    }

    // 使用参数化查询来防止 SQL 注入
    $sql = "SELECT username, hashed_password FROM users WHERE username = ?"; // 修改字段名称为 username
    $stmt = $conn->prepare($sql);
    $stmt->bind_param("s", $username); // 修改参数绑定为 username
    $stmt->execute();
    $stmt->store_result();

    if ($stmt->num_rows > 0) {
        $stmt->bind_result($db_username, $hashed_password);
        $stmt->fetch();
        if (password_verify($password, $hashed_password)) {
            // 登录成功，将用户重定向到登录成功页面
            header("Location: 我的音乐.html");
            exit;
        } else {
            echo "<p style='font-size: 16px;'>密码错误</p>";
            echo "<p>页面将在 <span id='countdown'>5</span> 秒后自动跳转。</p>";
           echo "<script>
               var countdown = 5; // 初始倒计时时间
   
               // 更新倒计时显示和跳转
               function updateCountdown() {
                   var countdownElement = document.getElementById('countdown');
                   countdownElement.textContent = countdown;
                   countdown--;
   
                   if (countdown < 0) {
                       // 当倒计时结束时跳转到目标页面
                       window.location.href = 'index.html';
                   } else {
                       // 继续更新倒计时
                       setTimeout(updateCountdown, 1000); // 每秒更新一次
                   }
               }
   
               // 启动倒计时
               updateCountdown();
           </script>";
        }
    } else {
           echo "<p style='font-size: 16px;'>不存在该账户！</p>";
           echo "<p>页面将在 <span id='countdown'>5</span> 秒后自动跳转。</p>";
           echo "<script>
               var countdown = 5; // 初始倒计时时间
   
               // 更新倒计时显示和跳转
               function updateCountdown() {
                   var countdownElement = document.getElementById('countdown');
                   countdownElement.textContent = countdown;
                   countdown--;
   
                   if (countdown < 0) {
                       // 当倒计时结束时跳转到目标页面
                       window.location.href = 'index.html';
                   } else {
                       // 继续更新倒计时
                       setTimeout(updateCountdown, 1000); // 每秒更新一次
                   }
               }
   
               // 启动倒计时
               updateCountdown();
           </script>";
       }

    // 关闭数据库连接
    $stmt->close();
    $conn->close();
}
?>