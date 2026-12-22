<svg xmlns="http://www.w3.org/2000/svg" viewBox="$view">
  <defs>
    <image id="art" width="1600" height="900" href="data:image/jpeg;base64,$logo"/>
    <filter id="key" color-interpolation-filters="sRGB">
      <feColorMatrix values="0 0 0 0 1
                             0 0 0 0 1
                             0 0 0 0 1
                             1.6 1.6 1.6 0 -.16"/>
    </filter>
    <mask id="foreground" maskUnits="userSpaceOnUse" x="0" y="0" width="1600" height="900">
      <g filter="url(#key)"><use href="#art"/></g>
      <!-- Keep dark markings within the leopard's silhouette. -->
      <path fill="white" d="M693 135 Q699 129 724 137 Q752 122 781 137 Q814 125 816 140 L804 166 Q803 205 788 216 L780 233 L767 245 L742 245 L726 231 L719 213 Q704 200 704 161 Z"/>
    </mask>
  </defs>
  <g mask="url(#foreground)"><use href="#art"/></g>
</svg>


