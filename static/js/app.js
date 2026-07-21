$(document).ready(function () {
    if ($('#inventoryFlowTable').length) {
        $('#inventoryFlowTable').DataTable({
            pageLength: 25,
            order: [[0, 'desc']],
            dom: '<"d-flex flex-wrap justify-content-between align-items-center gap-2 mb-3"lfB>rtip',
            buttons: [
                {
                    extend: 'excelHtml5',
                    text: '<i class="fas fa-file-excel me-2"></i> Export Excel',
                    className: 'btn btn-success btn-sm',
                    title: 'Inventory_Flow_Report',
                    exportOptions: {
                        columns: ':visible'
                    }
                }
            ]
        });
    }
});
