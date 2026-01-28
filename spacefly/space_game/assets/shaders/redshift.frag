#version 330 core
out vec4 FragColor;

uniform vec3 objectColor;
uniform float redshiftFactor;

void main()
{
    // 应用红移效果
    vec3 shiftedColor = objectColor;
    
    // 红移因子 < 1 时，颜色向红色偏移
    // 红移因子 > 1 时，颜色向蓝色偏移
    if (redshiftFactor < 1.0) {
        // 红移：减少蓝色和绿色分量
        shiftedColor.g *= redshiftFactor;
        shiftedColor.b *= redshiftFactor;
    } else if (redshiftFactor > 1.0) {
        // 蓝移：减少红色分量
        shiftedColor.r /= redshiftFactor;
    }
    
    FragColor = vec4(shiftedColor, 1.0);
}
