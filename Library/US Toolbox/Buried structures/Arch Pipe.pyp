<?xml version="1.0" encoding="utf-8"?>
<Element>
    <Script>
        <Name>USToolbox\Buried structures\ArchPipeSegment\ArchPipeSegment.py</Name>
        <Title>Arch Pipe Segment</Title>
        <Version>1.0</Version>
        <ReadLastInput>True</ReadLastInput>
        <UsePolyline>False</UsePolyline>
        <Interactor>False</Interactor>
    </Script>

    <!-- ═══════════════════════════════════════════════════════════════════
         Page 1 – General input
    ═══════════════════════════════════════════════════════════════════ -->
    <Page>
        <Name>General</Name>
        <Text>General</Text>

        <!-- Component name — (S) and (L) replaced with size/length in inches at build time -->
        <Parameter>
            <Name>Name</Name>
            <Text>Name</Text>
            <Value>Arch pipe (S) x (L)</Value>
            <ValueType>String</ValueType>
        </Parameter>

        <!-- Equivalent round size combobox – values mirror arch_pipe_dimensions.csv -->
        <Parameter>
            <Name>EquivRound</Name>
            <Text>Equivalent round size (S)</Text>
            <Value>36</Value>
            <ValueType>StringComboBox</ValueType>
            <ValueList>15|18|21|24|30|36|42|48|54|60|72|84|90|96|108|120|132</ValueList>
        </Parameter>

        <!-- Segment length in mm (Length returns value already in mm) -->
        <Parameter>
            <Name>Length</Name>
            <Text>Segment length (L)</Text>
            <Value>2438.4</Value>
            <ValueType>Length</ValueType>
            <MinValue>100</MinValue>
        </Parameter>

        <!-- Creation mode -->
        <Parameter>
            <Name>CreationMode</Name>
            <Text>Creation mode</Text>
            <Value>3D object</Value>
            <ValueType>StringComboBox</ValueType>
            <ValueList>PythonPart|3D object</ValueList>
        </Parameter>

    </Page>

    <!-- ═══════════════════════════════════════════════════════════════════
         Page 2 – Geometry Info (read-only display, updated by script)
    ═══════════════════════════════════════════════════════════════════ -->
    <Page>
        <Name>GeoInfo</Name>
        <Text>Geometry Info</Text>
        <Visible>False</Visible>

        <Parameter>
            <Name>Rise_ro</Name>
            <Text>Rise</Text>
            <Value>0</Value>
            <ValueType>Length</ValueType>
            <Enable>False</Enable>
            <Persistent>False</Persistent>
        </Parameter>

        <Parameter>
            <Name>Span_ro</Name>
            <Text>Span</Text>
            <Value>0</Value>
            <ValueType>Length</ValueType>
            <Enable>False</Enable>
            <Persistent>False</Persistent>
        </Parameter>

        <Parameter>
            <Name>Wall_ro</Name>
            <Text>Wall Thickness</Text>
            <Value>0</Value>
            <ValueType>Length</ValueType>
            <Enable>False</Enable>
            <Persistent>False</Persistent>
        </Parameter>

        <Parameter>
            <Name>R1_ro</Name>
            <Text>R1</Text>
            <Value>0</Value>
            <ValueType>Length</ValueType>
            <Enable>False</Enable>
            <Persistent>False</Persistent>
        </Parameter>

        <Parameter>
            <Name>R2_ro</Name>
            <Text>R2 (Crown Radius)</Text>
            <Value>0</Value>
            <ValueType>Length</ValueType>
            <Enable>False</Enable>
            <Persistent>False</Persistent>
        </Parameter>

        <Parameter>
            <Name>R3_ro</Name>
            <Text>R3 (Side Radius)</Text>
            <Value>0</Value>
            <ValueType>Length</ValueType>
            <Enable>False</Enable>
            <Persistent>False</Persistent>
        </Parameter>

    </Page>

</Element>

