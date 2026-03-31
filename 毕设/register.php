<?php
if ($_SERVER["REQUEST_METHOD"] == "POST") {
    // 获取注册表单提交的数据
    $username = $_POST["username"];
    $email = $_POST["email"];
    $password = $_POST["password"];

    // 假设数据库连接设置
    $servername = "localhost";
    $db_username = "root";
    $db_password = "root";
    $dbname = "test1";

    // 创建数据库连接
    $conn = new mysqli($servername, $db_username, $db_password, $dbname);

    // 检测连接是否成功
    if ($conn->connect_error) {
        die("连接失败：" . $conn->connect_error);
    }

    // 将密码存储为哈希值
    $hashed_password = password_hash($password, PASSWORD_DEFAULT);

    // 插入用户数据到数据库中
    $sql = "INSERT INTO users (username, email, hashed_password) VALUES (?, ?, ?)";
    $stmt = $conn->prepare($sql);
    $stmt->bind_param("sss", $username, $email, $hashed_password);

    if ($stmt->execute()) {
        // 注册成功，可以重定向到登录页面或其他页面
        header("Location: regiser-success.html");
        exit;
    } else {
        echo "注册失败：" . $conn->error;
    }

    // 关闭数据库连接
    $stmt->close();
    $conn->close();
}
?>
